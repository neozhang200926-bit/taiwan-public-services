#!/usr/bin/env python3
"""
Periodically re-checks each legal content item's source_url for changes.
Never publishes directly — on a detected change, it only flips the existing
item's status back to "pending" so it re-enters the review queue (ticket 05).
Idempotent: an item already pending is left alone, not re-flagged.

2026-12-27 (ticket 08) reliability fixes:
1. Volatile anti-CSRF/token input values (e.g. ASP.NET __RequestVerificationToken)
   are stripped before hashing. Previously these changed on every fetch,
   producing permanent false "source changed" alarms AND silently re-baselining
   the stored hash each run — which masks real content changes.
2. When system DNS cannot resolve a host (observed 2026-12-27: *.mca.gov.cn
   authoritative NS servers do not answer non-China resolvers — DNS EDE 22
   "No Reachable Authority"), resolution falls back to DoH (AliDNS first,
   then Cloudflare, then Google) and the fetch is pinned to the resolved IP
   via `curl --resolve`, keeping correct SNI/Host. Previously such items could
   never be checked from this host at all.
3. Fetching switched from urllib to curl (same tool the utilities refresh
   script already uses) so --resolve pinning, redirects and chunked transfer
   encoding are handled consistently.
4. Traffic counters are stripped before hashing: immigration.gov.tw pages carry
   a site-wide 瀏覽人次 counter (<span class="counter">) and a per-document
   資料點閱次數 counter, both of which increment over time (observed 535878 ->
   535881 within an hour). Without stripping, every counter bump triggers a
   false "source changed" — which silently flips approved items back to pending.
"""
import hashlib
import json
import re
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path

CONTENT_DIR = Path("/var/www/taiwan-public-services/content/legal")
STATE_FILE = Path("/var/www/taiwan-public-services/data/source-hashes.json")
LOG_FILE = Path("/var/www/taiwan-public-services/data/source-check.log")

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)

# Attribute names whose <input value="..."> is volatile per-request/per-render
# and must not take part in change detection.
VOLATILE_NAME_RE = re.compile(
    r"token|nonce|csrf|antiforgery|verification|viewstate|eventvalidation", re.I
)
INPUT_TAG_RE = re.compile(r"<input\b[^>]*>", re.I)
NAME_ATTR_RE = re.compile(r"""\bname\s*=\s*["']([^"']*)["']""", re.I)
VALUE_ATTR_RE = re.compile(r"""\bvalue\s*=\s*["'][^"']*["']""", re.I)

# Traffic counters: increment over time, are not content.
COUNTER_SPAN_RE = re.compile(
    r'(<span[^>]*class="[^"]*counter[^"]*"[^>]*>)[\s\S]*?(</span>)', re.I
)
COUNTER_LABEL_RE = re.compile(
    r"((?:資料)?點閱次數|瀏覽人次|點閱率|瀏覽數)\s*[:：]?\s*(?:<[^>]+>\s*)*[\d,]+"
)

# DoH resolvers tried in order. AliDNS first: it resolves inside China and can
# reach .gov.cn authoritative servers that foreign resolvers cannot.
DOH_ENDPOINTS = [
    ("https://dns.alidns.com/resolve", "application/json"),
    ("https://1.1.1.1/dns-query", "application/dns-json"),
    ("https://dns.google/resolve", "application/json"),
]


def parse_frontmatter(raw):
    m = FRONTMATTER_RE.match(raw)
    if not m:
        return {}, raw
    meta = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip()] = v.strip()
    return meta, m.group(2)


def set_status(raw, new_status):
    if re.search(r"^status:.*$", raw, re.MULTILINE):
        return re.sub(r"^status:.*$", f"status: {new_status}", raw, flags=re.MULTILINE)
    # No status field yet — insert one right after the closing frontmatter fence.
    return raw.replace("---\n", f"---\nstatus: {new_status}\n", 1)


def normalize_body(body: bytes) -> str:
    """Decode and strip volatile token input values + traffic counters,
    so hashing sees content only."""
    text = body.decode("utf-8", "replace")

    def strip_volatile(tag_match):
        tag = tag_match.group(0)
        name_m = NAME_ATTR_RE.search(tag)
        if name_m and VOLATILE_NAME_RE.search(name_m.group(1)):
            return VALUE_ATTR_RE.sub('value=""', tag, count=1)
        return tag

    text = INPUT_TAG_RE.sub(strip_volatile, text)
    text = COUNTER_SPAN_RE.sub(r"\1\2", text)
    text = COUNTER_LABEL_RE.sub(r"\1", text)
    return text


def doh_resolve(hostname: str, attempts: int = 2):
    """Resolve via DNS-over-HTTPS; return (ip, endpoint) or (None, None).

    Retries the whole endpoint list once: the VPS's local resolver has been
    observed to blip transiently, which also breaks resolving the DoH hosts
    themselves (seen 2026-12-27 ticket 08 run 1).
    """
    import time

    for attempt in range(attempts):
        result = _doh_resolve_once(hostname)
        if result[0]:
            return result
        if attempt + 1 < attempts:
            time.sleep(3)
    return None, None


def _doh_resolve_once(hostname: str):
    for endpoint, accept in DOH_ENDPOINTS:
        url = f"{endpoint}?name={urllib.parse.quote(hostname)}&type=A"
        try:
            req = urllib.request.Request(
                url, headers={"accept": accept, "User-Agent": "Mozilla/5.0"}
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read())
            if data.get("Status") == 0:
                ips = [
                    a["data"]
                    for a in data.get("Answer", [])
                    if a.get("type") == 1 and a.get("data")
                ]
                if ips:
                    return ips[0], endpoint
        except Exception:
            continue
    return None, None


def curl_fetch(url: str, pin_ip=None) -> bytes:
    parsed = urllib.parse.urlparse(url)
    cmd = ["curl", "-fsS", "--max-time", "25", "-L", "-A", "Mozilla/5.0"]
    if pin_ip:
        port = parsed.port or (443 if parsed.scheme == "https" else 80)
        cmd += ["--resolve", f"{parsed.hostname}:{port}:{pin_ip}"]
    cmd.append(url)
    proc = subprocess.run(cmd, capture_output=True, timeout=40)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", "replace")[:200]
        raise RuntimeError(f"curl exit {proc.returncode}: {err}")
    return proc.stdout


def fetch_body(url: str):
    """Fetch URL bytes. Tries system DNS first; on DNS failure falls back to DoH."""
    try:
        return curl_fetch(url), "system-dns"
    except RuntimeError as first_err:
        if "curl exit 6" not in str(first_err):  # 6 = could not resolve host
            raise
        hostname = urllib.parse.urlparse(url).hostname or ""
        ip, via = doh_resolve(hostname)
        if not ip:
            raise RuntimeError(
                f"DNS failed and DoH fallback found no answer for {hostname}"
            ) from first_err
        return curl_fetch(url, pin_ip=ip), f"doh-fallback({via} -> {ip})"


def log(msg):
    with LOG_FILE.open("a") as f:
        f.write(f"{msg}\n")


def main():
    state = {}
    if STATE_FILE.exists():
        state = json.loads(STATE_FILE.read_text())

    for path in sorted(CONTENT_DIR.glob("*.md")):
        raw = path.read_text()
        meta, _ = parse_frontmatter(raw)
        source_url = meta.get("source_url")
        if not source_url:
            continue

        try:
            body, note = fetch_body(source_url)
        except Exception as e:
            log(f"{path.name}: FETCH FAILED ({e}) — leaving item untouched")
            continue

        new_hash = hashlib.sha256(normalize_body(body).encode("utf-8")).hexdigest()
        old_hash = state.get(path.name)

        if old_hash is None:
            state[path.name] = new_hash
            log(f"{path.name}: baseline hash recorded ({note})")
            continue

        if new_hash != old_hash:
            if meta.get("status") == "pending":
                log(f"{path.name}: source changed again, already pending — no action ({note})")
            else:
                raw_updated = set_status(raw, "pending")
                path.write_text(raw_updated)
                log(f"{path.name}: source changed — flipped to status:pending for re-review ({note})")
            state[path.name] = new_hash
        else:
            log(f"{path.name}: no change ({note})")

    STATE_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()