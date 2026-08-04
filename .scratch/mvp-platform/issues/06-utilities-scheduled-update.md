# 06 — Automated scheduled updates for objective utilities data

**What to build:** A scheduled task that periodically fetches objective factual utility data (e.g. rates, outage notices) from official sources and republishes it directly to the utilities dashboard, with no manual review gate (per spec: objective factual data is eligible for full automation).

**Blocked by:** 02 — Fork Utilities Dashboard and wire into shell

**Status:** ready-for-agent

- [ ] A scheduled task runs on a defined interval and fetches from an official utilities data source
- [ ] Fetched data updates the live dashboard without requiring manual approval
- [ ] A failed fetch does not silently corrupt or blank out previously good data (fails safe, keeps last-known-good)
