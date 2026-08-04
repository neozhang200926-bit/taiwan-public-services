# 05 — Content review/publish workflow

**What to build:** An AI-draft → human-review → publish workflow for legal/cross-strait content. Drafted items are held in a "pending review" state and are not visible on the public site until the maintainer explicitly approves them.

**Blocked by:** 03 — Legal content module scaffold + single item rendering

**Status:** ready-for-agent

- [ ] A newly drafted content item defaults to a "pending review" status and does not appear on public pages
- [ ] The maintainer has a way to review a pending item (including its `source_url`) and mark it "approved"
- [ ] Only "approved" items render on public pages
- [ ] No code path publishes legal/cross-strait content without passing through this review gate
