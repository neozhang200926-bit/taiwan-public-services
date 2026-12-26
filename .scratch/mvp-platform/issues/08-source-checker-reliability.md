# 08 — Source-checker reliability: token false-positives + .gov.cn DNS fallback

**What to build:** Fix two confirmed defects in `scripts/check-legal-source-updates.py` that made the legal-content change detection untrustworthy:

1. **Dynamic-token false positives** — the script hashed the entire raw response body. The `taiwan-entry-document-name` source (immigration.gov.tw CP_QA) embeds an ASP.NET `__RequestVerificationToken` that changes on *every* request, so every daily run reported "source changed" and silently re-baselined the stored hash — a permanent false alarm that also *masks real changes* (the baseline is always refreshed to match whatever the page currently renders).
2. **`.gov.cn` unreachable from the SG host** — `c-smf.mca.gov.cn` (mainland-family-visit source) returns DNS `SERVFAIL / EDE 22 "No Reachable Authority"` from Google/Cloudflare resolvers: the `.gov.cn` authoritative NS servers do not answer non-China resolvers. The item could therefore never be checked from this host (known since ticket 07, still broken).

**Blocked by:** 07 — Scheduled update-check drafting for legal content

**Status:** done (2026-12-27)

- [x] Volatile `<input name="*token|nonce|csrf|antiforgery|verification|viewstate|eventvalidation*" value="...">` values are stripped before hashing, so change detection sees content only.
- [x] Traffic counters are stripped before hashing: immigration.gov.tw pages carry a site-wide `瀏覽人次` counter (`<span class="counter">`) and a per-document `資料點閱次數` counter, both incrementing over time (observed 535878 → 535881 within one hour). Found while verifying ticket 08: a counter bump between two checker runs produced a false "source changed" on an item whose `source_url` had NOT changed — and the same mechanism would silently flip *approved* items back to pending. Stripping both patterns (span.counter contents + `點閱次數/瀏覽人次/點閱率/瀏覽數` label+number) makes the page hash stable across days.
- [x] On system-DNS failure (curl exit 6), resolution falls back to DNS-over-HTTPS — AliDNS (`dns.alidns.com`, resolves inside China and can reach `.gov.cn` NS) first, then Cloudflare, then Google — and the fetch is pinned to the resolved IP via `curl --resolve` (correct SNI/Host preserved). DoH resolution retries the endpoint list once (the VPS resolver blips transiently — observed run 1 of the deploy test).
- [x] Fetching switched from urllib to curl (same tool the utilities refresh script uses) so `--resolve`, redirects and chunked encoding behave consistently.
- [x] State reset before first run of the new script (old hashes were raw-body hashes; new hashes are normalized — comparing across formats would false-flip every approved item). Old state kept at `data/source-hashes.json.bak-20261227-prerefix` / `.bak-20261227-prerefix2`; old scripts at `check-legal-source-updates.py.bak-20261227-ticket08` / `.bak-20261227-precounters`.

## Comments

- 2026-12-27: Deployed + verified with 4 consecutive manual runs on the server:
  - Runs 3 & 4: **all four items `no change`** — hashes stable across consecutive fetches.
  - `taiwan-entry-document-name`: stable despite the per-request token → normalization works; the old "source changed" signal is confirmed dead.
  - `mainland-family-visit-stay-period`: `doh-fallback(dns.alidns.com -> 129.227.71.60)` then `-> 129.227.71.59` on consecutive runs — **different CDN IPs, same hash** → content is node-consistent, no CDN-induced false positives. The item is checked again for the first time since 2026-08-09.
  - Statuses untouched by the runs (approved stays approved; no false flips).
  - Content sanity check of the mca page via the DoH path: real page (title 「大陆居民申请赴台探亲停留期间有何规定？ - 海峡两岸婚姻家庭服务网」), body contains 「每年合计以3次为限。每次停留期间为2个月，并不得办理延期」— matches the approved summary (see ticket 09 for the full re-verification).
- 2026-12-27: Counter-strip verification (same day, after the first deploy): 5 consecutive fetches of the 送件須知 page → identical 60812-byte bodies and identical normalized hashes; with counters stripped the hash no longer moves when 瀏覽人次/點閱次數 increment. NOTE: an earlier "60812 vs 41973 bytes" scare was a units mix-up (raw bytes vs decoded characters on a CJK page), not node inconsistency — 5/5 fetches confirmed stable.
- 2026-12-27: Local repo aligned with server review state: `short-term-family-visit-stay-period.md` was `status: approved` locally but `pending` on the server (the checker flipped the deployed copy when its source really changed after the 2026-08-09 baseline). Repo copy set to `pending` so a future redeploy cannot silently bypass the review gate.
- Note: the checker edits the *deployed* copy under `/var/www/...`; the repo copy must be kept in sync manually until a write-back path exists (tracked in ticket 09 comments).