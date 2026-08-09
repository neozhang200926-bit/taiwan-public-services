# 02 — Fork Utilities Dashboard and wire into shell

**What to build:** The public utilities data module, integrated into the shared navigation shell, showing at least one real utility data category (e.g. electricity rates or outage notices) end to end.

**Blocked by:** 01 — Scaffold project + navigation shell, deployed offshore

**Status:** done

- [x] ~~Taipei-City-Dashboard forked~~ — **scope change (2026-08-09, user-approved):** Taipei-City-Dashboard is a 1.1GB three-service system (FE+BE+DE, DB, ETL). Forking/operating it was judged too heavy for this ticket's bar ("show one real data category"). Switched to calling Taiwan/Taipei open government data APIs directly client-side — extensible later (more categories, own DB/cache, charts) without redoing this decision.
- [x] Dashboard reachable from the shared navigation shell
- [x] At least one real data category renders live data (not mock data) — Taipei Water Department outage notices (`webs.water.gov.taipei/apps/outage.asmx/outageOpenData`), fetched client-side (CORS open), 15 live entries rendering
- [x] Footer still credits Taipei-City-Dashboard since it remains the architectural reference / upstream for the eventual dashboard visualization approach; AGPL "view source" link still pending a public repo (tracked, not blocking)

## Comments

- 2026-08-09: Verified via live browser render at http://161.118.218.118/utilities/ — 15 real outage notices displayed with area, time window, and publish date.
