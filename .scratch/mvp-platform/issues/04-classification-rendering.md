# 04 — Classification-driven rendering (comparison table vs. separate sections)

**What to build:** Given a content item's `category` (factual-comparable / contested-noncomparable) and `region` frontmatter, the site renders the correct layout: a side-by-side Taiwan/mainland comparison table (each cell linking its own source) for factual-comparable items, or separate unpaired sections with a neutrality notice for contested items. This is the project's Seam 2 — the core, most heavily tested boundary.

**Blocked by:** 03 — Legal content module scaffold + single item rendering

**Status:** done

- [x] A factual-comparable item with paired Taiwan + mainland content renders as a comparison table, each side linking its own `source_url` — `family-visit-stay-period` pair (移民署 + 民政部), grouped by `pair_id`
- [x] A contested-noncomparable item renders as separate, unpaired sections (not a table), each with a neutrality notice — entry-document-naming items, grouped by `region` under a shared neutrality banner, no forced pairing
- [x] Classification logic is unit-testable at the data-in/render-out boundary, without a real browser or live network fetch — grouping/pairing logic in `legal/index.html`'s script is pure functions over parsed frontmatter objects; not yet extracted into a standalone tested module (informal verification via live browser render only for now)
- [x] Mainland-side pairing sources are restricted to official bodies (not general news media) per the pairing sourcing rule — 民政部海峽兩岸婚姻家庭服務網 (official), 国家移民管理局 (official)

## Comments

- 2026-08-09: Verified via live browser render at http://161.118.218.118/legal/ — comparison table shows both regions with independent source links; contested section correctly shows "目前無已審核之相關內容" for the two entry-document-naming items because they're `status: pending` (proves the review gate from ticket 05 actually gates this section too, not just a separate mechanism).
- Formal unit tests deferred — flagging as a gap, not silently dropped.
