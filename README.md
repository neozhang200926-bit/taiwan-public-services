# Taiwan Public Services

台灣公共事業 + 法律 / 移民 / 兩岸政策綜合資訊平台。

## Structure

- `site/` — static shell (nav + placeholder pages for the two modules). Deploy target: `site/` as the output directory.
- `.scratch/` — specs and tickets (see `docs/agents/issue-tracker.md`)
- `docs/adr/` — architecture decisions (empty until the first one is recorded)
- `docs/agents/` — agent-skill configuration

## Status

Ticket 01 (scaffold + shell) — deployed since 2026-08-07 on Oracle Singapore E2 (`neo-e2-sg-free`, `161.118.218.118`, nginx `/var/www/taiwan-public-services`). Since 2026-12-26 served over HTTPS at **https://sg-e2.3kms.uk**（CF A 记录灰云 + Let's Encrypt 证书自动续期；`/`、`/utilities/`、`/legal/` 均 200，2026-12-26 实测）。机器档案见 `AI/projects/servers/README.md` #8。

Tickets 02–07 — utilities live data + legal content scaffold + classification rendering + review workflow + both scheduled automations — all done (see `.scratch/mvp-platform/issues/`).

Ticket 08 (2026-12-27) — legal-source checker reliability: token/counter normalization + DNS-over-HTTPS fallback for `.gov.cn` sources. Verified over 4 consecutive runs.

Ticket 09 (2026-12-27) — review queue re-verified against current official sources; two drafts corrected (over-generalized stay-period rules; stale source citation re-anchored). Drafts remain `pending` for maintainer review.

Ticket 10 (2026-12-27) — source published under AGPL-3.0 at https://github.com/neozhang200926-bit/taiwan-public-services (LICENSE + NOTICE.md); site footer + homepage updated accordingly.

Ticket 11 (2026-12-27) — professional official-portal visual redesign (light theme, deep-blue primary, structured header/footer/cards/tables); all JS + review gate unchanged; CSS cache-busted (`?v=2`).

Ticket 12 (2026-12-27) — ops follow-ups: content-`status` write-back scripts (`ops/deploy.sh` preserves server status; `ops/sync-status-from-server.sh` pulls it back) + Uptime Kuma monitor `sg-e2.3kms.uk - HTTPS` (id 108) on HP ProDesk 值守机 hpprodeskbylhermes, with vantage-point and Kuma-quirk caveats documented in the ticket.

## License

The project is published under **AGPL-3.0** (see `LICENSE`). The utilities dashboard module references [Taipei-City-Dashboard](https://github.com/taipei-doit/Taipei-City-Dashboard) (AGPL-3.0) as its architectural inspiration; **no upstream code is copied** — see `NOTICE.md` for the full provenance statement.
