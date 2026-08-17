#!/usr/bin/env python3
"""
Periodically re-checks each legal content item's source_url for changes.
Never publishes directly — on a detected change, it only flips the existing
item's status back to "pending" so it re-enters the review queue (ticket 05).
Idempotent: an item already pending is left alone, not re-flagged.
"""
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

CONTENT_DIR = Path("/var/www/taiwan-public-services/content/legal")
STATE_FILE = Path("/var/www/taiwan-public-services/data/source-hashes.json")
LOG_FILE = Path("/var/www/taiwan-public-services/data/source-check.log")

FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n(.*)$", re.DOTALL)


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


def fetch_hash(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        body = resp.read()
    return hashlib.sha256(body).hexdigest()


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
            new_hash = fetch_hash(source_url)
        except Exception as e:
            log(f"{path.name}: FETCH FAILED ({e}) — leaving item untouched")
            continue

        old_hash = state.get(path.name)
        if old_hash is None:
            state[path.name] = new_hash
            log(f"{path.name}: baseline hash recorded")
            continue

        if new_hash != old_hash:
            if meta.get("status") == "pending":
                log(f"{path.name}: source changed again, already pending — no action")
            else:
                raw_updated = set_status(raw, "pending")
                path.write_text(raw_updated)
                log(f"{path.name}: source changed — flipped to status:pending for re-review")
            state[path.name] = new_hash
        else:
            log(f"{path.name}: no change")

    STATE_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
