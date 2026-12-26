# NOTICE — Provenance & Licensing

## Licensing

This project is licensed under the GNU Affero General Public License, Version 3
(see `LICENSE`). The corresponding source is published at:

    https://github.com/neozhang200926-bit/taiwan-public-services

## Relationship to Taipei-City-Dashboard

The public-utilities dashboard module was originally planned as a fork of
[Taipei-City-Dashboard](https://github.com/taipei-doit/Taipei-City-Dashboard)
(AGPL-3.0, Taipei City Government open-source project). On 2026-08-09 the scope
was changed (project-owner approved, see
`.scratch/mvp-platform/issues/02-utilities-dashboard-fork.md`):
Taipei-City-Dashboard is a ~1.1 GB three-service system (frontend + backend +
data pipeline, database, ETL), and forking/operating it was judged
disproportionate for the MVP goal of "showing one real data category."

Instead, the utilities module calls Taipei open-government-data APIs directly
(client-side), starting with the Taipei Water Department outage-notice feed:

    https://webs.water.gov.taipei/apps/outage.asmx/outageOpenData

**No code from Taipei-City-Dashboard is copied into this repository.** It is
credited as the architectural reference and inspiration for the dashboard
approach (see the project site footer).

This project is nevertheless published under AGPL-3.0 — the same license as the
upstream reference — per the project spec's disclosure decision, and to keep the
door open for future code reuse from AGPL-licensed upstreams without licensing
conflict.

## Modifications

All modifications are tracked in the git history and in the issue files under
`.scratch/mvp-platform/issues/`. Notable later changes:

- 2026-12-27 (tickets 08/09): fixed the legal-source checker — dynamic-token
  and traffic-counter normalization before hashing, and a DNS-over-HTTPS
  fallback (AliDNS first) for `.gov.cn` sources whose authoritative nameservers
  do not answer non-China resolvers; re-verified the content review queue
  against current official sources and corrected two drafts.