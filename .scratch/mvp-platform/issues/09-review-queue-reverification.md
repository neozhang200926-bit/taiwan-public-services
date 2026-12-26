# 09 — Re-verify the review queue against current official sources

**What to build:** Now that the checker is trustworthy (ticket 08) and the `mca.gov.cn` source is reachable again, re-verify every content item in the review queue against its current official source, fix any draft that drifted or miscites, and hand the maintainer a clean review brief. **The human approval gate (user stories 11/19) is NOT closed by this ticket** — drafts stay `pending` until Neo reviews.

**Blocked by:** 04, 05, 08

**Status:** done — Neo approved all 3 drafts 2026-12-27; all 4 items public

## Audit results (2026-12-27, all sources fetched from the SG host — the same vantage point the checker uses)

### 1. `mainland-family-visit-stay-period.md` — approved, factual pair → ✅ re-verified, accurate, no draft change

- Source reachable again via the new DoH fallback (never checkable from this host before ticket 08).
- Page: 海峡两岸婚姻家庭服务网 (`c-smf.mca.gov.cn`, under `mca.gov.cn`) Q&A「大陆居民申请赴台探亲停留期间有何规定？」
- Original text: 「依问答第55题第1款、第3款、第4款、第5款、第7款规定申请探亲者，**每年合计以3次为限。每次停留期间为2个月，并不得办理延期**。」
- Summary claims 2 個月 / 3 次 / 不得延期 → match. Nuance: the rule is conditioned on the Q55 sub-clauses; the summary's 「多数申請人」 hedge is acceptable.

### 2. `short-term-family-visit-stay-period.md` — pending, factual pair (taiwan side) → ⚠️ draft over-generalized; revised

- The cited 送件須知 page (immigration.gov.tw, 大陸地區人民申請進入臺灣地區探親或延期照料送件須知) prescribes stay periods **per applicant category**, not one universal rule:
  - 二親等內血親及其配偶（最常見類別）：3 個月、不得延期、每年 ≤2 次（例外：父母/繼父母 1–3 個月得延期每次 ≤3 個月、每年總停留 ≤6 個月；子女懷孕7個月以上/生產流產後2個月未滿得延期1次 ≤3 個月）
  - 三親等內血親及其配偶：1 個月、不得延期、每年 ≤6 次
  - 依親居留/長期居留者之二親等內血親及其配偶：2 個月、不得延期、每年 ≤3 次
  - 第4–11款：2 個月、不得延期、每年 ≤3 次
  - 長期探親：6 個月、得延期核給 ≤6 個月
- Old draft stated 「原則為 3 個月…不得申請延期…不得逾 2 次」 as if universal → **revised**: scoped to the most common category, added a category-variation paragraph. The 父母/繼父母 exception paragraph and the 長期探親 paragraph were verified accurate and kept.
- `last_updated` → 2026-12-27. Status remains `pending`.

### 3. `taiwan-entry-document-name.md` — pending, contested → ⚠️ source rotated out from under the claim; re-anchored

- Old source (CP_QA `type=社會交流(探親)` page) **no longer contains the term 入出境許可證** (verified: raw count 0; the only 入台證 occurrence is the site-search hotlink 「網路申請入台證」). The page now carries 9 Q&A items dated 2022–2023, none about document naming.
- The claim itself is true and verified on the same site: the 送件須知 page lists 「入出境許可證正本」 among required documents and mentions 「入出境許可證效期」.
- **Fix**: `source_url` → 送件須知 page (same URL as item 2); body adds a concrete 「例如…列為應備文件」 anchor so the claim is checkable at the cited source. `last_updated` → 2026-12-27. Status remains `pending`.
- For Neo: if you prefer a dedicated document-name page over the 送件須知 for this item, swap the source at review time.

### 4. `mainland-entry-document-name.md` — pending, contested → ✅ re-verified, accurate, no draft change

- Source (`nia.gov.cn/n741440/n741547/c757556/content.html`) = 《中国公民往来台湾地区管理办法》 full text (1991 国务院令第93号, 2015 修订), published by 国家移民管理局.
- Original text 第二十二条: 「大陆居民往来台湾的旅行证件**系指大陆居民往来台灣通行證**和其他有效旅行证件。」（第二十四、二十五条同用此语）
- Summary claims the 办法 uses 「大陆居民往来台灣通行證」（通称「台胞證」） → match. 「台胞證」 is a common-name gloss, not claimed to appear on the page.
- Caveat found during verification: **nia.gov.cn returns the body gzip-compressed regardless of `Accept-Encoding`** — the checker hashes raw bytes (fine, deterministic), but any future content-reading tooling must decompress first (this nearly caused a false "term missing" reading during this audit).

## Review queue after this ticket

| item | status | action needed |
|---|---|---|
| mainland-family-visit-stay-period | approved | none (re-verified ✅) |
| short-term-family-visit-stay-period | **approved (Neo 2026-12-27)** | — |
| taiwan-entry-document-name | **approved (Neo 2026-12-27)** | — |
| mainland-entry-document-name | **approved (Neo 2026-12-27)** | — |

All 4 items public. The family-visit comparison pair renders both sides for the first time.

## Follow-ups (not done here)

- The checker flips `status` on the **deployed** copy only; the repo copy must be kept in sync manually (drift risk — this audit found one stale `approved` in the repo). A write-back path or a "repo canonical, deploy syncs both ways" decision is needed.
- Items 2 and 3 now cite the same source URL (送件須知). Acceptable, but a dedicated terminology page would be cleaner for item 3.
- If more legal content is added, reuse this audit pattern: fetch from the SG host, decompress if needed, verify each claim against the cited page before drafting.

## Comments

- 2026-12-27: Neo approved the 3 corrected drafts (「批准」). Repo + server copies flipped `pending` → `approved` (commit ccb1d7b); checker re-run clean (4× `no change`, no flips). Browser-verified live render: pair table both cells filled, contested section both items, 0 error boxes, 0 placeholders.
- 2026-12-27 (post-approval polish): the completed pair exposed a renderer heading bug — the pair `<h3>` stripped only 大陸/台灣 from 「大陸地區人民短期探親停留期限」, rendering the meaningless fragment 「地區人民短期探親停留期限」. Fixed the derivation to strip the full official term as one unit (commit after ccb1d7b); live-verified heading = 「短期探親停留期限」. No content text changed.
- 2026-12-27: All four sources fetched and read in full from the SG host. Revised drafts for items 2 & 3 deployed to `/var/www/taiwan-public-services/content/legal/` (both remain `pending`, so nothing new was public). Checker re-run clean: all four `no change`, statuses untouched.