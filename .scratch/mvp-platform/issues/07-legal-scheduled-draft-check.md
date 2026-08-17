# 07 — Scheduled update-check drafting for legal content

**What to build:** A scheduled task that periodically re-checks official sources referenced by existing legal/cross-strait content, and when a change is detected, generates an updated draft that enters the review queue from ticket 05 — never publishing directly.

**Blocked by:** 04 — Classification-driven rendering (comparison table vs. separate sections), 05 — Content review/publish workflow

**Status:** done

- [x] A scheduled task runs on a defined interval and checks each published item's `source_url` for changes — `scripts/check-legal-source-updates.py` via crontab `0 3 * * *`, hashes each `source_url`'s response body and compares to the last-known hash in `data/source-hashes.json`
- [x] A detected change produces a new "pending review" draft (via the 05 workflow), not a direct publish — flips the existing item's `status:` back to `pending` in place (re-enters the review gate from ticket 05); does not create a parallel "shadow" file, so there's exactly one file per topic and no drift between "live" and "draft" copies
- [x] No detected change results in no action (idempotent — doesn't spam duplicate drafts) — an item already `pending` is left alone on repeat detection, logged as "already pending — no action"

## Comments

- 2026-08-09: First run established baseline hashes for 3/4 items. The 4th (`mainland-family-visit-stay-period.md`, source on `mca.gov.cn`) failed DNS resolution from this Singapore VPS — logged and left untouched rather than guessed at. This is a real, not hypothetical, mainland-source reachability gap from this host; worth revisiting if it recurs (may need a different check vantage point for mainland .gov.cn sources specifically).
- Design choice: flips status on the *existing* file rather than writing a separate "diff" file, to avoid two competing copies of the same content item existing at once.
