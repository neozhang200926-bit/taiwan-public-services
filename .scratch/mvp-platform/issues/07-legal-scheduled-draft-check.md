# 07 — Scheduled update-check drafting for legal content

**What to build:** A scheduled task that periodically re-checks official sources referenced by existing legal/cross-strait content, and when a change is detected, generates an updated draft that enters the review queue from ticket 05 — never publishing directly.

**Blocked by:** 04 — Classification-driven rendering (comparison table vs. separate sections), 05 — Content review/publish workflow

**Status:** ready-for-agent

- [ ] A scheduled task runs on a defined interval and checks each published item's `source_url` for changes
- [ ] A detected change produces a new "pending review" draft (via the 05 workflow), not a direct publish
- [ ] No detected change results in no action (idempotent — doesn't spam duplicate drafts)
