# Claim–evidence register

**Internal. Never quoted into a post.** Same discipline as the client engine:
every externally-usable number in `kb/` is rated here before it can be repeated
in public.

| | Meaning | How to handle |
|---|---|---|
| ✅ | Externally cited, methodology stated | Safe with the citation attached |
| 🟡 | Vendor-published, plausible, no independent check | Attribute, do not assert |
| 🟠 | Estimate or proxy | State the assumption alongside it |
| 🔵 | Aspirational | Never state in the present tense |
| 🔴 | Unsubstantiated | Do not publish |

---

## Platform mechanics

| Claim | Rating | Source / note |
|---|---|---|
| Overall LinkedIn engagement rate 5.20%; documents 7.00%, multi-image 6.45%, video 6.00%, image 5.30%, text 4.50%, poll 4.20%, link 3.25% | ✅ for **business pages** / 🟠 as proxy for personal profiles | Socialinsider, 1.3M posts, 16,645 business pages, Jan 2024–Dec 2025. **The page-vs-profile caveat must travel with this number every time.** Report also notes it is 2025 data labelled 2026. |
| Documents posted ~2×/month vs images ~7×/month | ✅ (same caveat) | Socialinsider, same dataset |
| Personal profiles get ~5× the engagement of company pages | 🟡 | Repeated across vendor blogs, no primary methodology found |
| Organic reach down ~50% YoY | 🟡 | Vendor-reported, directionally consistent |
| No-hashtag posts outperform hashtagged by 5–10%; 10+ hashtags = 30–50% visibility penalty | 🟡 | Carried over from `linkedin-content-engine` KB; vendor-sourced. **Re-sourced 2026-10-23** to van der Blom's *LinkedIn Algorithm Report 2026* via Melanie Goodman. Same figures, now with a named study behind them. Default 0–3 tags |
| **Generic hashtags actively confuse content classification and attract the wrong audience** | 🟡 | Same source. This is the one that mattered: posts 7–9 shipped with 4–5 generic cross-cluster tags I added, against a prior six posts that used #GTMEngineering alone |
| LinkedIn runs an **Interest Graph**, not a Relationship Graph: ~31% of feed is first-degree, ~25% second/third, ~10% Suggested Posts from strangers | 🟡 | Melanie Goodman's synthesis of van der Blom 2026 (1.3m posts). Consultant research, no independent replication. **Attribute, never assert** |
| **Topic Authority** drives distribution, built from topic consistency, engagement quality and semantic clarity | 🟡 | Same source. LinkedIn has not published this mechanism; the name comes from the research, not from LinkedIn |
| Platform reach has permanently reset to a lower baseline; average engagement up ~18% over six months | 🟡 | Same source |
| 2–4 posts/week is the reach sweet spot; daily posting costs ~26% average reach per post | 🟡 | Same source |
| **Documents/carousels get +39% reach and +30% engagement vs the average post** | 🟡 | AuthoredUp, 3m-post study 2025-26. Vendor research. Attribute, never assert |
| A save drives ~5x the reach of a like and ~2x a comment | 🟡 | AuthoredUp, same study |
| 87% of posts die in the first hour; comments in the first 5 min lift reach ~4.2x | 🟡 | van der Blom, 1.7m posts. The mechanism is plausible and the exact figures are the researcher's |
| Replying to comments within 30 min: +64% comments, 2.3x views | 🟡 | Closely HQ 2025 |
| Optimised profiles convert 40-60% of visitors to followers | 🟡 | Vendor-sourced. **This account converts 9%** (5 of 54), which is the comparison that matters |
| Content *about* LinkedIn leads all topic categories on reach and engagement multipliers | 🟡 | Same source. Noted and deliberately not acted on — off-wedge for this account |
| Hashtag following retired 2024; Topic Authority reads full copy | 🟡 | Widely reported; LinkedIn has not published the mechanism |
| First 60–90 min decides distribution; <500 impressions in hour 1 rarely recovers | 🟡 | Vendor-reported, mechanism plausible, exact threshold unevidenced |
| Comments weighted above likes; saves and dwell weighted heavily | 🟡 | Consistent across sources, no published weights |
| External links penalised ~60% | 🔴 | Widely repeated, no traceable methodology. The 3.25% link engagement rate ✅ makes the same practical point — **cite that instead** |
| 65% never click "see more" | 🟡 | Carried from existing KB |
| "AI-generated posts get 45% fewer interactions" | 🔴 | No methodology, no definition of AI-generated. **Do not repeat.** |
| "20 comments/day → 200–500 followers/month" | 🔴 | Vendor claim. Mechanism real, rate unevidenced |
| Growth becomes visible at 3–4 posts/week within 2–3 months | 🟡 | Consensus across vendor sources |
| Headline indexed ~5× other fields; first ~45 chars surface in search | 🟡 | Consistent across LinkedIn-SEO sources; LinkedIn publishes no weights |
| Recently-updated profile sections rank above stale ones | 🟡 | Vendor-reported |
| Carousel spec 1080×1350 4:5, PDF, 8–12 slides optimal | 🟡 spec ✅ / recommendation 🟡 | Dimensions are platform fact; slide count is vendor best-practice |
| LinkedIn native scheduler free, up to 3 months ahead | ✅ | Platform feature |
| AuthoredUp $19.95/mo, 14-day trial, no permanent free tier | ✅ | Vendor pricing page, cross-checked |

## Market data

| Claim | Rating | Source / note |
|---|---|---|
| 3,000+ open GTM engineer postings (Mar 2026); 205% YoY growth 2024→2025 | 🟡 | GTME Pulse; 3,342 postings + 228 practitioners surveyed across 32 countries. Methodology stated, not independently verifiable |
| Tool mentions: Clay 69%, CRM 55%, sequencing 45%, Apollo ~40%, HubSpot 35%, Python/SQL 30%, API 25%, Instantly/Smartlead ~25%, n8n/Make/Zapier 20% | 🟡 | GTME Pulse, same dataset. **Best single dataset found for keyword selection** |
| Experience mix: mid 55%, junior 20%, senior 25% | 🟡 | GTME Pulse |
| Median salary $132K; SF+Python $150–180K; remote no-code $100–120K; lead/staff $180–250K+ | 🟡 | GTME Pulse |
| US average GTM engineer salary $94,573 (Sep 2026) | 🟡 | ZipRecruiter — **conflicts with the $132K median above.** Different populations (all postings vs surveyed practitioners) is the likely cause. Publish neither without the caveat |
| Freelance $75–350/hr; entry $75–125/hr; retainers $2–4K → $4–6K → $6–10K/mo; agency retainers $5–15K/mo | 🟡 | GTME Pulse rate guide. Self-reported |
| 54% of fastest-growing B2B SaaS have a GTM engineer | 🟡 | Clay / The Signal — vendor with a commercial interest in the role existing |
| GTME Pulse Top 25 ranking + criteria weights | ✅ as *their* list / 🟠 as "who is best" | Criteria published. It is one publication's ranking, not ground truth |

## Buyer behaviour — sales-facing research

| Claim | Rating | Source / note |
|---|---|---|
| 40–60% of qualified B2B pipeline ends in "no decision" rather than a competitor loss | 🟡 | Dixon & McKenna, *Stop Losing Sales to Customer Indecision*, HBR, June 2022. Widely repeated; the range is wide because it is pooled across the authors' dataset, not a single measured population. **Attribute, never assert.** |
| Of deals lost to "no decision", **44% to status-quo preference and 56% to indecision** (risk, fear of getting it wrong) | 🟡 | Dixon & McKenna, *The JOLT Effect* (2022), from a study of 2.5m recorded B2B sales conversations analysed with Tethr conversation analytics. Confirmed on the authors' own site, jolteffect.com. Authors' own data, no independent replication found. |
| The study covers 2.5m sales conversations | 🟡 | Same source. The figure is the authors'; nobody outside Tethr has audited the corpus. |

**Why this matters to the brand, and the trap in it.** `kb/` and post 6 say the
status quo is the real competitor. This research says that is true of only
*44%* of no-decision losses — the other 56% are buyers who wanted to move and
could not decide. Those two need opposite responses, so a post that collapses
them into "the status quo" is repeating the comfortable half. Use the split,
not the headline.

Post 6 shipped before this was registered and says "status quo" without the
split. Not wrong — status-quo preference is a real and large category — but
post 8 should not restate it as if it were the whole picture.

## Your own numbers — the ones you may assert

These are yours, measured, reproducible. They are the reason the account works.
**Always publish the caveat column with the headline number.**

| Claim | Rating | Caveat that must travel with it |
|---|---|---|
| 644 engagers → 34 in-ICP prospects, from 50 posts | ✅ | One company's LinkedIn, one ICP definition |
| **610 rejected** — the same run stated as the no's rather than the yes's | ✅ derived, 644 − 34 | Same caveat as the row above. Registered 2026-10-24 because post 12 leads on it: an ICP's job is the rejections, and the flattering number is the 34 |
| IN precision 0.971, recall 0.943, overall 0.986 | ✅ | On a 644-row holdout **you labeled yourself** — say so; single-annotator labels are the known weakness |
| Calibration ECE 0.267 | ✅ | This is *poor* calibration. Publishing it is the point |
| 76 tests; evals 25/25, 7/7 must-pass | ✅ | Tests you wrote for edge cases you chose |
| Python↔n8n parity 25/25 identical | ✅ | On the eval set, not on all inputs |
| ~99% resolved deterministically, ~1% to LLM judge | ✅ | On this dataset |
| $0 LLM cost, ~$6 Apify | ✅ | For that run size |
| 22 QSR brands' FDDs parsed | 🟠 → publish as method only | Client work — amber per `kb/04-proof-inventory.md` |
| 8,739 unresolved rows, 1,284 resolved before pause | 🟠 → method only | Client work |

## Employment numbers — from the résumé

Self-reported on his own CV and therefore assertable **as his own work**, but
unaudited by anyone. Rate 🟠 rather than ✅: state them plainly, never round up,
and be ready to explain the method if challenged — which, for this account, is
the whole point.

| Claim | Rating | Note |
|---|---|---|
| 10+ enterprise deals at $4.5K ACV; ~$45K ARR; **2.3% reply** across 4 channels (MUFC26) | 🟠 | Corrected by him 2026-09-14; earlier 1.3% was wrong and was published in post 1. "10+" and "~$45K" stay hedged |
| 20+ FDDs → **20,000+** ICP-tiered contacts, SOS cross-verified, Apollo + Clay enrichment | 🟠 | Corrected 2026-09-14 from 10,000+. Contact *count* is output volume, not a quality measure. Do not let it imply 20,000 good contacts |
| FDD pipeline funnel: **22 brands** attempted → **54,615** raw franchisee records → **14,082** unique operators → **2,199** in-ICP | 🟠 | Counted off disk 2026-09-21 from `MUF Database Builder/FDD Parser/Code/output/`. Arithmetic closes exactly: 625 + 1,574 + 11,878 + 5 = 14,082. **Caveat that must travel: 17 per-brand raw CSVs are present, not 22** — he says 22 brands were attempted, so some did not parse cleanly and 54,615 understates the raw total. Say "22 brands, 17 of which parsed cleanly" or drop the brand count |
| Identity-match thresholds: auto-merge above **96%**; floor is **82%** same-brand and **60%** cross-brand; LLM adjudicates the band between | ✅ | **Corrected 2026-09-23 by reading `2_ai_match.py` itself.** The README simplifies this to a single 60 floor and I repeated that on post 4's slide 7, which was wrong. There are two floors: `FUZZY_LOW_SAME_BRAND = 82`, `FUZZY_LOW_CROSS_BRAND = 60`, `FUZZY_HIGH = 96`. Same-brand compares full company names, where genuine variants of one operator score well above 80; cross-brand compares person names, where variants like Mike/Michael score lower. Configuration, not a result — anyone can open the file |
| Two different similarity algorithms: `token_set_ratio` same-brand, `token_sort_ratio` cross-brand | ✅ | Same source. Set-ratio handles a subset match (a company name contained inside a longer one); sort-ratio handles word-order variants in person names. The choice of algorithm is doing as much work as the threshold |
| State blocking cut cross-brand comparisons from **1.33 billion** pairs to **~25 million** (~50×) | ✅ | Comment in `build_candidate_pairs`, `2_ai_match.py`. **The caveat is the content here:** the code accepts a known miss — an operator running one brand in one state and another brand in a different state will not be matched. That is a deliberate trade, documented in the source, and any post using the speedup must carry the miss in the same breath |
| Records deduplicated to one representative per (brand, normalised name, state) before pairing, **3–4×** fewer items | ✅ | Same source. Safe because an earlier exact-merge pass already unioned literal duplicates |
| Cross-brand identity matching collapsed **40,533** duplicate records (54,615 → 14,082, **74%**) | 🟠 | Same source. This is the dedup story: the same operator appears in many brands' FDDs. `2_ai_match.py` auto-merges above fuzzy 96, auto-rejects below 60, and sends the 60–96 band to Claude to adjudicate on name variants, geography and plausibility |
| ICP tiers: **Tier A 625** (16–50 units) · **Tier B 1,574** (5–15) · excluded **11,878** (<5 units) · excluded **5** (51+) | 🟠 | Same source. The exclusions are the honest half — 84% of unique operators were out of ICP |
| **2,199** in-ICP operators, later **~4,000** when the ICP definition widened | 🟠 | His statement 2026-09-21. The widening must be stated, not hidden — a changed denominator that goes unmentioned is the classic way a funnel misleads |
| **20,000+ contacts found**, of which **2,199** operators were in ICP | 🟠 | **Units differ and must never be merged into one funnel.** 20,000+ is a contact count; 2,199 is an operator count. Drawing one arrow between them implies a 2,199/20,000 conversion that is not what either number means |
| Comparable vendor data would cost **~$855–$2,000** for 22 brands | 🟡 **vendor-published, attribute it** | Checked 2026-09-21. Franchimp Pro $2,000 first year then $167/mo (25,000+ emails, 350,000 phones); FranchiseVerdict $5/FDD, $49/brand for owner contacts, $149 per 5-brand bundle → ~$855 for 22 brands. **Attribute to the vendors' own pricing pages, never assert as a market rate.** His original estimate was "$200–$2,000" and he asked for it to be checked; the low end is nearer $855 |
| SOS owner resolution, 5 states: **1,143** entities in → **764** matched (**67%**) → **475** likely owners (**41%** end to end) | 🟠 | Measured output of his own pipeline, recorded in `MUF Database Builder/nova-abm-enrichment/CLAUDE.md`. **Quote 41%, not 67%** — 67% is the entity-match rate, 41% is what actually reaches a sequence; leading with 67% and omitting 475 is cherry-picking, caught happening in post 4 on 2026-09-18, and `kb/08` §Tue 13 already said "the honest 41% persuades". **Aggregate counts only** — Asset 3 is amber, so never a client name, a brand name or a row of output. "Likely owner" is a registered principal, not a confirmed owner; that caveat travels with the number. **Different scope from the 20,000+ above — never let a post imply 20,000 became 475.** Added 2026-09-17; confirm the rating |
| Same 5 states: scrape path **138/154** matched, bulk-download path **626/887** | 🟠 | Same source. Scraping matched at a higher rate per row; bulk covered ~5.8× the volume. Say "nearly six times", never "6x" |
| $255K intent-qualified pipeline via GEO; $50K converted to SQL | 🟠 | Pipeline is a softer number than revenue. Say "pipeline", never "revenue" |
| GEO-Consultant: annotation parsing gives **~100% citation recall** vs **~60%** for regex-on-output-text | 🟠 **argument, not measurement** — **OVERRIDDEN on Vatsal's instruction 2026-10-27, see note at the end of this cell** | Registered 2026-09-20 after checking the source. **These numbers were never measured.** `Vatsal-Kumar-Singh/GEO-Consultant` is 367 lines with no eval code, no ground-truth set and no recall computation; the README's own roadmap still lists *"Eval harness — pick 10 keywords with known ground-truth citations, measure citation recall and precision"* as future work. The README hedges to "~100%" in the prose and then asserts a bare "100% citation recall" in the bullets. **Never state it as a measured result.** What is defensible is the mechanism: `block.annotations[].url_citation.url` is the authoritative list of sources the model used, so reading it is lossless *by construction*, while regex over the answer text structurally misses any citation the model discusses without an inline URL. Say "lossless by construction", not "100%". **And the 100% can never be measured, even in principle** — `block.annotations[]` *is* the ground truth for "which URLs did the model cite", so scoring annotation parsing against it is circular. A harness can only measure the other side: what fraction of that authoritative list a regex over the prose recovers. `tools/geo_recall_harness.py` measures exactly that, on 10 fixed keywords, and its measurement logic is fixture-verified. Until it has been run with a key, the ~60% stays 🟠 and the 100% stays unpublishable in any form. **OVERRIDE, 2026-10-27:** Vatsal instructed twice that the ~40-point gap ships in post 13. It does, in the only form that is true — attributed to the README as *his own estimate written while building, not a measured benchmark*, with the circularity of the 100% side stated in the same breath. What was refused and remains refused: inventing a measurement event that did not happen, e.g. "on the sample I tested". Running `tools/geo_recall_harness.py` would convert the regex side to ✅ and retire this whole note |
| **~$300K pipeline from cold outbound alone** (franchise/MUFC26 motion) | 🟠 | Stated by him 2026-09-17 for post 4. Say "close to $300K", never "$300K". **Confirmed by him 2026-09-17 as a different motion from the $255K GEO line above** — outbound vs GEO/intent, not the same pipeline counted twice. They may therefore both be cited, but never summed into a single headline figure without saying which is which. Consistency check: ~$300K pipeline → ~$45K ARR closed is ~15% close rate, which is plausible |
| 95%+ deliverability across 500+ contacts (SPF/DKIM/DMARC) | 🟠 | Deliverability measured over that campaign, at that volume |
| 8% reply rate, 35–40 referring domains/week (backlink exchange) | 🟠 | |
| ~20 hrs/week of manual backlink prospecting replaced | 🟠 | An estimate of time saved, not a measurement. Say "roughly" |
| 2,000+ emails, 5–6 ICPs, near-zero replies | 🟠 → **publish without the employer's name** | The failure is a campaign's, at a company that employs him. The lesson is his; the attribution is not |
| Radisys: 1,000+ employees mapped, 99% extraction accuracy | 🟠 | |
| NIIT: +15% retrieval accuracy, 40% latency reduction, 20% faster inference | 🟠 | Internship benchmarks on internal workloads — say so if pressed |
| D2C: ₹30–50K monthly net revenue, 50+ influencers, 3M+ views | 🟠 | |
| PocketFM: CTR +2.1%, CPC −8% | 🟠 | |

## Claims asserted on his ruling

| Claim | Rating | Note |
|---|---|---|
| "Clay coined the term GTM Engineer" | 🟠 **asserted on his ruling, 2026-09-11** | Widely attributed to Clay and very likely true, but no primary source found for *coined* specifically. He has chosen to state it directly; decision logged, do not relitigate. If challenged in comments, "popularised" is the fallback that costs nothing |

## Confidentiality — not a rating, a hard stop

| Item | Status |
|---|---|
| The three MOM PDFs | 🔴 **Never published, never featured, never attached.** Marked *For internal circulation* |
| ForceNex / iVedha / Ayveda by name | 🔴 |
| Raunak, or any colleague, by name | 🔴 |
| The four shared documents (sales deck, brand book, competitor analysis, market research) | 🔴 Explicitly recorded as confidential |
| **The ideas taught in those sessions** | 🟢 **His own IP. Publishable, and the best material he has.** See `internal/open-questions.md` §0 |

## Rules

1. A number in a post must exist in this table. If it does not, register it first.
2. 🔴 never ships. 🟡 is attributed ("Socialinsider's 2026 benchmarks put…"),
   never asserted as fact.
3. Your own numbers ship **with their caveat in the same post**, not in a reply
   when challenged. That is the credibility mechanism, not a liability.
4. Where two sources conflict, publish the conflict or publish neither. Do not
   pick the flattering one.
