# 03 — Legal content module scaffold + single item rendering

**What to build:** The legal/cross-strait content module, built on a content-first foundation (Markdown + frontmatter, not the dashboard framework), integrated into the shared navigation shell. Renders one real sample content item end to end — no comparison logic yet.

**Blocked by:** 01 — Scaffold project + navigation shell, deployed offshore

**Status:** done

- [x] Content module reachable from the shared navigation shell
- [x] One real content item renders, sourced from a Markdown file with frontmatter: `last_updated`, `source_url`, `category`, `region` — 移民署「大陸地區人民短期探親停留期限」，`source_url` points at the real 移民署 page
- [x] The item displays its `last_updated` date, the disclaimer string ("僅供參考，請以官方原文為準"), and a prominent clickable link to `source_url`
- [x] Missing `source_url` or `last_updated` on a content item is treated as a hard error and does not render/publish — client-side check in `renderItem()`, renders a visible `.content-error` box instead of the item

## Comments

- 2026-08-09: Content stored as Markdown+frontmatter under `site/content/legal/`, parsed client-side (no build step / backend needed yet — consistent with the ticket 02 "start simple, extend later" decision). Verified via live browser render at http://161.118.218.118/legal/.
- No review/publish workflow yet (that's ticket 05) — this single item was hand-approved by the user in conversation before deploying, informal for now.
