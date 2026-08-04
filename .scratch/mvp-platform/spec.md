Status: needs-triage → ready-for-agent

# Taiwan Public Services Platform — MVP

## Problem Statement

台湾使用者目前需要在多个分散的政府网站（水电燃气事业单位、移民署、陆委会等）之间来回查找信息，才能拼凑出完整的生活/权益图景。没有一个整合入口能同时提供：(1) 民生公共事业的即时数据（停电停水公告、资费等），以及 (2) 与两岸往来、居留、探亲相关的法规要点及其官方原文出处。使用者也缺乏一个可信、中立呈现两岸对应政策差异的地方——现有报道往往带立场，难以只看事实。

## Solution

建立一个双模块整合网站：

1. **公共事业数据看板**（Fork 自台北市政府官方开源项目 [Taipei-City-Dashboard](https://github.com/taipei-doit/Taipei-City-Dashboard)，AGPL-3.0），呈现水电燃气等民生数据。
2. **法律/移民/两岸政策内容站**，以台湾官方原文为准，做归纳整理+原文链接并存；对于可核实的客观事实规定（居留天数、探亲手续等），提供台湾-大陆对照表；涉及称谓/立场/评论性内容，只做分区罗列并附中立性提示标签。

两个模块通过统一导航壳整合，各自独立部署/测试。

## User Stories

1. As a Taiwan resident, I want to see real-time public utility data (electricity/water/gas outage notices, rates), so that I can plan around service disruptions.
2. As a Taiwan resident, I want a single dashboard for multiple utility categories, so that I don't have to visit separate agency websites.
3. As a user researching cross-strait travel/residency rules, I want a summarized explanation of the relevant Taiwan regulation, so that I can quickly understand my situation without reading full legal text.
4. As that same user, I want a direct link to the original official source next to every summary, so that I can verify accuracy myself.
5. As that same user, I want to see the last-updated date on every legal summary, so that I know how current the information is.
6. As that same user, I want a visible disclaimer stating "for reference only, defer to the official original text", so that I understand the summary is not authoritative.
7. As a user comparing cross-strait policy on a concrete matter (e.g. family visit procedures, residency duration), I want a side-by-side comparison table of Taiwan's rule and mainland China's corresponding rule, each with its own original-source link, so that I can compare facts without needing to read two separate government sites.
8. As that same user, I want comparison tables limited to objectively verifiable facts (numbers, dates, procedures, eligibility conditions), so that the comparison doesn't editorialize contested political framing.
9. As a user browsing content that touches contested terminology or political framing (status, naming, policy rationale), I want each side's content shown in separate, non-paired sections with a neutrality notice, rather than a forced side-by-side comparison, so that the site doesn't appear to be taking a position.
10. As the site maintainer, I want a documented, reusable rule for classifying "factual/comparable" vs "contested/non-comparable" content, so that classification decisions are consistent and explainable rather than ad hoc.
11. As the site maintainer, I want every legal/cross-strait content item to require a manual review step before publishing, so that summarization errors don't reach users unreviewed.
12. As the site maintainer, I want objective factual data (utility rates, outage notices) to be eligible for fully automated scheduled updates without a manual review gate, so that time-sensitive public-safety-adjacent information stays current without bottlenecking on me.
13. As the site maintainer, I want the public utilities dashboard codebase to comply with the AGPL-3.0 license of its upstream (Taipei-City-Dashboard), including retaining copyright notices, documenting my modifications, and publishing my own source code, so that the project stays legally compliant and properly attributed.
14. As a visitor to the site, I want a visible link to the project's own source code repository, so that the AGPL-3.0 network-use disclosure requirement is satisfied.
15. As the site maintainer, I want the legal/cross-strait content module built on a separate content-oriented foundation (not the data-dashboard framework), so that long-form articles, frontmatter metadata (update date, source link, category, neutrality tag), and review workflows are naturally supported.
16. As the site maintainer, I want the two modules (utilities dashboard and legal content site) to share a single navigation shell, so that the site presents as one coherent product to visitors despite having different underlying technical foundations.
17. As the site maintainer, I want to defer any mainland-China-specific hosting/deployment/ICP-filing (备案) work, and deploy the MVP only to an offshore host, so that I don't take on the compliance complexity of mainland hosting before validating the core product.
18. As a solo/part-time maintainer, I want the overall architecture designed up front to accommodate all planned modules (utilities, transit, weather, law, cross-strait comparison), even though only a subset will be built first, so that later expansion doesn't require large-scale rearchitecting.
19. As the site maintainer, I want AI-assisted drafting of legal/cross-strait content (initial summary + source links + classification tag), with myself as the final human reviewer before publish, so that content production is faster without removing the human accountability gate.
20. As the site maintainer, I want a scheduled task capability to periodically re-check official sources for changes and generate an update draft, so that stale content is flagged for review rather than silently going out of date.
21. As a user on the legal/cross-strait content pages, I want to clearly tell apart "Taiwan official original text", "AI/maintainer-authored summary", and "mainland China official/reported original text", so that I know which parts are primary source vs. secondary summary.
22. As the site maintainer, I want the comparison-pairing decision (which Taiwan item corresponds to which mainland item) to prefer official mainland sources over general news media when a pairing is made, so that the site doesn't appear to selectively cite tabloid or low-credibility sources.

## Implementation Decisions

- **Two independently deployable modules** behind one shared navigation shell:
  - **Utilities Dashboard**: forked from Taipei-City-Dashboard (AGPL-3.0). Retain upstream license, copyright notices; document all modifications; publish this project's own source under AGPL-3.0-compatible terms; surface a "view source" link in the site footer to satisfy AGPL's network-use clause.
  - **Legal/Cross-Strait Content Site**: built on a content-first foundation (e.g. a static-site/docs generator with Markdown + frontmatter support), not the dashboard framework. Each content item is a Markdown file with frontmatter fields: `last_updated`, `source_url` (official original), `category` (factual-comparable / contested-noncomparable), `region` (taiwan / mainland / n/a).
- **Classification rule** (applies uniformly, drives whether a comparison table or a separate-section layout is used):
  - **Factual/comparable**: concrete numbers, dates, procedures, eligibility conditions that are independently verifiable → eligible for a side-by-side Taiwan/mainland comparison table, each cell linking its own original source.
  - **Contested/non-contestable** [sic: non-comparable]: naming, status, policy-rationale, evaluative language → Taiwan and mainland content shown in separate, unpaired sections, each with a neutrality notice ("this section presents one side's framing; see the other region's section for its perspective"), no forced 1:1 pairing.
- **Pairing sourcing rule**: when a factual comparison pairs a Taiwan item with a mainland item, the mainland side must be an official body's own publication (e.g. 国台办/国务院台办 or equivalent), not general news media, to keep source credibility consistent on both sides.
- **Content lifecycle**: AI drafts (summary + source link + category/region tags) → human (site maintainer) reviews and approves → publish. No fully-automated publish path for legal/cross-strait content.
- **Utilities data lifecycle**: objective factual data (rates, outage notices) may be fully automated via a scheduled task that fetches from official sources and republishes without a manual gate.
- **Disclaimer requirement**: every legal/cross-strait content item displays its `last_updated` date and a fixed disclaimer string ("仅供参考，请以官方原文为准") near the summary, with the `source_url` rendered as a prominent clickable link, not buried.
- **Deployment**: MVP deploys to an offshore host only (e.g. Vercel/Cloudflare/GitHub Pages-class). Mainland China hosting/ICP filing (备案) is explicitly deferred, not designed for in this spec.
- **Priority**: utilities dashboard and legal/cross-strait module are equal priority; if maintainer time is constrained, legal/cross-strait module takes precedence.
- **Attribution**: any reused open-source code must retain upstream license/copyright, with modifications documented — no unattributed reuse ("不想盗版人家的东西").

## Testing Decisions

- Good tests here exercise **external, observable behavior** — given a content item's frontmatter, does the site render the correct layout (comparison table vs. separate sections), the correct disclaimer, and the correct source link — not internal implementation details of the renderer.
- **Seam 1 (top-level)**: the two modules (utilities dashboard, legal content site) are tested independently; no cross-module integration test is needed at MVP since they only share a nav shell.
- **Seam 2 (content classification, priority module)**: given a content item's frontmatter (`category`, `region`, `source_url`, `last_updated`), the classification/rendering logic is tested at the data-in/HTML-or-component-out boundary — no real browser or live network fetch required. Cases to cover: factual-comparable item renders a paired comparison table with both source links; contested item renders separate sections with the neutrality notice; missing `source_url` or `last_updated` is treated as a hard error (content should never publish without them).
- No existing test suite in this greenfield repo to follow as prior art; the above establishes the pattern going forward.

## Out of Scope

- Mainland China hosting, ICP filing (备案), or any mainland-specific access optimization.
- Transit, weather, and other public-utility categories beyond water/electricity/gas for the MVP (architecture should allow adding them later, per user story 18, but they are not built now).
- Any legal document drafting, legal advice, or filing assistance ("不起草法律文书") — the site only summarizes and links to official text.
- Fully automated (no human review) publishing of legal/cross-strait content.
- A general two-sided "which side is right" evaluative comparison — the site never adjudicates, only presents facts and links.

## Further Notes

- Upstream reference: [Taipei-City-Dashboard](https://github.com/taipei-doit/Taipei-City-Dashboard), AGPL-3.0.
- This spec captures the outcome of an extended `/grilling` session; several scope reversals occurred during that session (legal module deferred, then reinstated as equal-priority; cross-strait comparison rejected, then reinstated with the classification-rule safeguard). The decisions recorded here are the final, confirmed state.
- Content neutrality is a recurring risk surface for this project — any future feature touching cross-strait content should re-check against the classification rule above rather than improvising a new presentation format.

## Comments
