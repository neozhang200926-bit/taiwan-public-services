# 03 — Legal content module scaffold + single item rendering

**What to build:** The legal/cross-strait content module, built on a content-first foundation (Markdown + frontmatter, not the dashboard framework), integrated into the shared navigation shell. Renders one real sample content item end to end — no comparison logic yet.

**Blocked by:** 01 — Scaffold project + navigation shell, deployed offshore

**Status:** ready-for-agent

- [ ] Content module reachable from the shared navigation shell
- [ ] One real content item renders, sourced from a Markdown file with frontmatter: `last_updated`, `source_url`, `category`, `region`
- [ ] The item displays its `last_updated` date, the disclaimer string ("仅供参考，请以官方原文为准"), and a prominent clickable link to `source_url`
- [ ] Missing `source_url` or `last_updated` on a content item is treated as a hard error and does not render/publish
