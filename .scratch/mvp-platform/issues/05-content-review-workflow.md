# 05 — Content review/publish workflow

**What to build:** An AI-draft → human-review → publish workflow for legal/cross-strait content. Drafted items are held in a "pending review" state and are not visible on the public site until the maintainer explicitly approves them.

**Blocked by:** 03 — Legal content module scaffold + single item rendering

**Status:** done (MVP — manual/file-based, not a full CMS)

- [x] A newly drafted content item defaults to a "pending review" status and does not appear on public pages — `status: pending` in frontmatter, two live examples confirmed hidden from `/legal/`
- [x] The maintainer has a way to review a pending item (including its `source_url`) and mark it "approved" — `/legal/review.html`, lists every item with status badge + source link; approving today means hand-editing the frontmatter `status:` field and redeploying (no button/backend yet — acceptable for a one-person MVP, revisit if a second reviewer joins)
- [x] Only "approved" items render on public pages — `legal/index.html` filters on `meta.status === "approved"` before any rendering happens
- [x] No code path publishes legal/cross-strait content without passing through this review gate — the public page has exactly one data path (fetch → parse → filter by status → render); there is no alternate publish path to bypass

## Comments

- 2026-08-09: This is intentionally the simplest workflow that satisfies the acceptance criteria — a real "click approve" button would need a backend + auth, which is out of scope for a static site MVP. The gate is real (verified: pending items are actually absent from the DOM, not just visually hidden), just manually operated.
