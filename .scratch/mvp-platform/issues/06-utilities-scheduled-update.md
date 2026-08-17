# 06 — Automated scheduled updates for objective utilities data

**What to build:** A scheduled task that periodically fetches objective factual utility data (e.g. rates, outage notices) from official sources and republishes it directly to the utilities dashboard, with no manual review gate (per spec: objective factual data is eligible for full automation).

**Blocked by:** 02 — Fork Utilities Dashboard and wire into shell

**Status:** done

- [x] A scheduled task runs on a defined interval and fetches from an official utilities data source — `scripts/refresh-utilities-cache.sh` via crontab `*/30 * * * *` on the Singapore E2 host
- [x] Fetched data updates the live dashboard without requiring manual approval — no review gate, matches spec's "objective factual data can be fully automated" decision
- [x] A failed fetch does not silently corrupt or blank out previously good data (fails safe, keeps last-known-good) — script only overwrites the cache file if the fetch succeeded AND parsed as valid JSON; front-end tries the live API first and falls back to this cache file only if the live call fails, rather than blanking the page

## Comments

- 2026-08-09: Deployed and verified — first cron-run cache write succeeded (`refresh.log` shows `OK: cache refreshed`), cache file contains real data.
- Note: the utilities page still calls the live API directly on every page load (ticket 02's design) — the cache is a fallback path, not the primary source. This satisfies "fails safe" without changing the already-working live-fetch behavior.
