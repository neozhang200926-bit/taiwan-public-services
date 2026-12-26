# 10 — Publish project source under AGPL-3.0 + fix stale homepage copy

**What to build:** Satisfy the spec's disclosure decisions (user stories 13/14): publish this project's own source under an AGPL-3.0-compatible license with a visible "view source" link on the site, and document the (non-)relationship to Taipei-City-Dashboard accurately. While in the footer, fix the homepage copy that still said the modules were "under construction" months after they went live.

**Blocked by:** 01

**Status:** done (2026-12-27)

- [x] `LICENSE` — full AGPL-3.0 text (gnu.org canonical, 661 lines).
- [x] `NOTICE.md` — provenance: Taipei-City-Dashboard is the architectural reference only; **no upstream code copied** (scope change documented in ticket 02); published under AGPL-3.0 anyway per spec, keeping future AGPL reuse clean.
- [x] Public repo created: https://github.com/neozhang200926-bit/taiwan-public-services (verified public, full history pushed).
- [x] Site footer (all 3 public pages): 「尚未發佈」placeholder replaced with the GitHub link; attribution corrected from 「部分程式碼衍生自」to 「看板構想與架構參考自…未使用其程式碼」(accurate per ticket 02).
- [x] Homepage nav 「查看源碼」 now points to this project's repo (was the upstream repo).
- [x] Homepage copy: 「目前處於架設初期…建置中」 replaced with live status (both modules 已上線; legal module notes its AI-draft → human-review → publish flow).
- [x] Secret scan before publishing: working tree + full git history — no credentials/tokens/keys (only the word "token" in checker docs). Repo 680K, no large files.
- [x] Deployed to SG-E2 and verified live (all pages 200, footer link present, repo reachable).

## Comments

- 2026-12-27: Repo created via `gh repo create --public --source . --push` under Neo's authenticated account (`neozhang200926-bit`). Pre-publish scan clean.
- Note: the AGPL "view source" obligation is satisfied by the public repo link in the footer of every public page. If the repo ever moves, the footer links on all three pages must be updated together (they are identical strings).