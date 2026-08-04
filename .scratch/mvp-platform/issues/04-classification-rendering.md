# 04 — Classification-driven rendering (comparison table vs. separate sections)

**What to build:** Given a content item's `category` (factual-comparable / contested-noncomparable) and `region` frontmatter, the site renders the correct layout: a side-by-side Taiwan/mainland comparison table (each cell linking its own source) for factual-comparable items, or separate unpaired sections with a neutrality notice for contested items. This is the project's Seam 2 — the core, most heavily tested boundary.

**Blocked by:** 03 — Legal content module scaffold + single item rendering

**Status:** ready-for-agent

- [ ] A factual-comparable item with paired Taiwan + mainland content renders as a comparison table, each side linking its own `source_url`
- [ ] A contested-noncomparable item renders as separate, unpaired sections (not a table), each with a neutrality notice
- [ ] Classification logic is unit-testable at the data-in/render-out boundary, without a real browser or live network fetch
- [ ] Mainland-side pairing sources are restricted to official bodies (not general news media) per the pairing sourcing rule
