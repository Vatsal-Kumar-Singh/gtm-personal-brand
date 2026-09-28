# Proof inventory — your shipped work, converted into a content queue

The reason this account can work from a standing start: you are not looking for
things to say. You have nine assets — five shipped systems, a body of original
theory, employment results with revenue attached, a GEO practice, and an
open-source project. Most GTM creators have one. **50 posts are queued below.**

This file is the backlog; `08-content-calendar.md` is the schedule. Pull from
here, do not brainstorm.

**Publishability is set per asset and it is a hard gate.** Green = yours to
publish. Amber = publish the *method*, never the client, the data or the name.
Red = do not post. When in doubt it is amber, and the mechanism is almost always
the interesting half anyway.

---

## Asset 1 — Goodera ICP classifier 🟢 GREEN

Public repo, your own take-home, your own numbers. The single strongest asset
you have. It should carry the first month.

*LinkedIn engagers → ICP-scored prospect list. Deterministic gates resolve ~99%;
LLM judge sees the ambiguous ~1% and may abstain. Python is the brain, n8n the
weekly orchestrator, parity-checked 25/25.*

Hard numbers available: 50 posts → 644 engagers → 34 in-ICP · IN precision 0.971
· recall 0.943 · overall 0.986 · 76 tests · evals 25/25, 7/7 must-pass · ECE
0.267 · $0 LLM, ~$6 Apify.

| # | Post | Archetype | Format |
|---|---|---|---|
| 1 | 644 engagers → 34 prospects, and the holdout I built to prove it | Measured result | Doc carousel |
| 2 | Why 99% of my ICP classifier never calls an LLM | Contrarian mechanism | Text |
| 3 | My classifier is 98.6% accurate and badly calibrated. Both are true. | Failure | Text |
| 4 | I let the model say "I don't know" — `needs_review` beat guessing | Contrarian mechanism | Text + image |
| 5 | Building a 644-row labeled holdout by hand, and what it cost me | Measured result | Doc carousel |
| 6 | Python and n8n running the same rules: how I proved 25/25 parity | Teardown | Doc carousel |
| 7 | The competitor veto: one rule that removed more false positives than the LLM | Signal engineering | Text |
| 8 | $0 in LLM spend. $6 in scraping. Here's the whole bill. | Cost | Text + image |

## Asset 2 — Frontline hiring-signal scraper 🟢 GREEN

Public on GitHub. Apollo export → count of open frontline/hourly roles per
company. No LLM in the data path; deterministic and re-runnable.

| # | Post | Archetype | Format |
|---|---|---|---|
| 9 | Job postings are an intent signal and almost nobody scores them | Signal engineering | Text |
| 10 | I put a hard $15 cap on every run. It changed how I designed the pipeline. | Cost | Text |
| 11 | A full C: drive silently killed a 8,700-row scrape. No error. | Failure | Text |
| 12 | Deterministic by design: why there is no LLM in this data path | Contrarian mechanism | Doc carousel |
| 13 | Shipping a scraper a non-technical user can run by double-clicking | Teardown | Doc carousel |

## Asset 3 — State SOS enrichment (Nova / MUF) 🟠 AMBER

Method is yours; the client, the target list and the output data are not.
Publish the technique and the public-data insight. Never a company name, never a
row of output, never the client.

| # | Post | Archetype | Format |
|---|---|---|---|
| 14 | Secretary of State registries: the owner-contact source your data vendor doesn't have | Signal engineering | Doc carousel |
| 15 | Bulk download beats scraping — when the state gives you the file, take the file | Teardown | Text |
| 16 | Fuzzy-matching LLC names at scale: where it breaks | Teardown | Text + image |
| 17 | Beating Imperva without being a jerk about it: rate, patience, headless | Teardown | Text |

## Asset 4 — FDD franchise parser 🟠 AMBER

22 QSR brands' Franchise Disclosure Documents → structured franchisee data.
FDDs are public filings; the extracted dataset and the client are not.

| # | Post | Archetype | Format |
|---|---|---|---|
| 18 | Franchise Disclosure Documents are public, structured, and nobody is mining them | Signal engineering | Doc carousel |
| 19 | LLM extraction over 22 inconsistent document formats: what held, what didn't | Teardown | Doc carousel |
| 20 | Every extraction pipeline needs a "this document disagrees with itself" branch | Failure | Text |

## Asset 5 — Content engineering 🟠 AMBER

**Reframed 2026-09-10.** `linkedin-content-engine` is not a GTM tool, it is a
*content engineering* artefact — and content engineering is a role argument
nobody in this market is making. That makes it the most ownable position in the
calendar, not a footnote.

**The argument, which is Act V of the calendar:**

GTM engineering solved distribution. Lists, enrichment, routing, sequencing,
deliverability — all of it now has an owner and a toolchain. What it left behind
is content, which is still produced the way it was in 2015: a calendar, a
freelancer, and a vibe check.

**Content ops manages a calendar. Content engineering builds a system** — with
deterministic gates, an independent judge, an eval harness, a claim-evidence
register, and reproducible rendering. Same discipline as GTM engineering, applied
to the other half of the funnel.

You can make this case rather than assert it, because you have built both.

| # | Post | Pillar | Format |
|---|---|---|---|
| 64 | Your marketing team needs a GTM engineer **and** a content engineer | P | Carousel |
| 65 | What a content engineer actually does, and how it differs from content ops | P | Text |
| 66 | Why both roles fail when you only hire one | P | Text |
| 67 | The GTM engineer builds the pipe. The content engineer builds what goes through it. | P | Text |

Post 64 is the flagship. If it lands, this is bigger than a three-week act — it
is a category, and probably the newsletter.

### The engine itself

The generalised `linkedin-content-engine` is yours. **Everything iVedha- or
ForceNEX-specific is 🔴 RED** — client canon, internal rulings, unpublished
positioning. The architecture and the engineering lessons are green; the
employer's material is not. If a post would embarrass you in a review with
leadership, it is red.

| # | Post | Archetype | Format |
|---|---|---|---|
| 21 | A content pipeline that refuses to publish its own bad drafts | Teardown | Doc carousel |
| 22 | A claim-evidence register: 33 of 62 claims had no source | Measured result | Text |
| 23 | My test suite was green while the thing it named went unprotected | Failure | Text |
| 24 | A gate that could never fire, because another gate always satisfied it | Failure | Text |
| 25 | Rendering is verified by looking, not by asserting | Failure | Text + image |

## Asset 6 — Peoplebox GTM work 🟢 GREEN (with one amber)

Your own results at a YC-backed B2B SaaS, **Jan–Jun 2026 — a six-month stint**,
run alongside a final semester. Naming a former employer for *your own results*
is normal and expected on LinkedIn.

**Lead with the six months.** Every number in this asset landed inside two
quarters from a standing start. Spread across an open-ended "Present" they read
as ordinary; dated, they read as unusual. The compression is part of the claim.

The one exception is marked below: a failure belongs to the campaign, not to a
company you name. Still true now that they are a former employer — publicly
attaching a past employer's name to a poor result tells a future one exactly how
you will talk about them.

| # | Post | Archetype | Format |
|---|---|---|---|
| 26 | 10+ enterprise deals at $4.5K ACV off a 2.3% response rate — the whole motion | Measured result | Doc carousel |
| 27 | 20+ FDDs → 20,000+ ICP-tiered contacts, cross-verified against SOS filings | Proprietary signal | Doc carousel |
| 28 | 95%+ deliverability is a DNS problem before it is a copy problem | Teardown | Doc carousel |
| 29 | Scoring de-anonymised visitors with RB2B and routing them before an SDR wakes up | Teardown | Doc carousel |
| 30 | $255K in pipeline from GEO. What "GEO-driven demand gen" actually meant in practice | Measured result | Text + image |
| 31 | Building a voice-AI demo per prospect: VAPI + Lovable, tailored to their hiring workflow | Teardown | Text + image |
| 32 | 2,000+ emails, 5–6 ICPs, near-zero replies 🟠 **no employer name** | Failure | Text |
| 74 | What a GTM engineer can stand up in six months from a standing start | R | Carousel |

## Asset 7 — your own theory 🟢 GREEN (ideas) · 🔴 RED (the documents)

The teaching from the August GTM sessions. **This is the most differentiated
material you own** — it is original, it is not on the internet, and it does not
depend on a repo anyone has to read.

**The MOM PDFs themselves are red.** Marked *For internal circulation*, they name
a colleague and a client service line, and they reference four documents recorded
as confidential. `internal/open-questions.md` §0 is the ruling. The ideas travel;
the documents do not; nobody gets named.

| # | Post | Archetype | Format |
|---|---|---|---|
| 33 | A GTM engineer's job is judging what to automate — not automating | Contrarian mechanism | Text |
| 34 | You are not losing to competitors. You are losing to the status quo. | Contrarian mechanism | Text |
| 35 | "Which car were you driving before?" — one question that reveals budget, intent and seriousness | Contrarian mechanism | Text |
| 36 | Lead generation and demand creation are not different channels. The same ad can be either. | Contrarian mechanism | Doc carousel |
| 37 | TOFU/MOFU/BOFU is buying intent, not topic — and every model I tested gets it wrong | Contrarian mechanism | Doc carousel |
| 38 | Four reasons your LLM is confidently wrong, and none are fixable by prompting | Contrarian mechanism | Doc carousel |
| 39 | Never let an agent grade its own homework | Contrarian mechanism | Text |
| 40 | Over-reliance on AI is the death of a GTM engineer | Contrarian mechanism | Text |
| 41 | Every AI company's site is black and turquoise now. Here is why. | Contrarian mechanism | Doc carousel |
| 42 | A marketer sits in three mindsets: ICP, salesperson, tech team | Contrarian mechanism | Text |
| 43 | Case-study views are the strongest buying signal you are not scoring | Proprietary signal | Text |

## Asset 8 — SEO / GEO / AEO 🟢 GREEN

Newly important, few real practitioners, and you have shipped it. This pillar
reaches an audience the other four do not.

| # | Post | Archetype | Format |
|---|---|---|---|
| 44 | I gave GPTBot and ClaudeBot the keys, and blocked the rest — llms.txt in practice | Proprietary signal | Text + image |
| 45 | A multi-LLM citation tracker that replaced ~20 hrs/week of backlink prospecting | Cost | Text + image |
| 46 | Being the answer instead of the tenth link: what changed in SEO when models became the front door | Contrarian mechanism | Doc carousel |

## Asset 9 — LLM Council (open source) 🟢 GREEN

Five model families answer independently, two judges score against a rubric,
never same-family judging. Emits a decision object with an *earned* confidence
score, checked citations and a hash-chained audit log.

The README line is the whole pitch and should be quoted directly: *"The hard part
isn't wiring up API calls. It's not lying."*

| # | Post | Archetype | Format |
|---|---|---|---|
| 47 | Five model families, cross-judging, never same-family. Why my council refuses to agree with itself. | Teardown | Text + image |
| 48 | An earned confidence score: never let a model's self-confidence become the system's confidence | Contrarian mechanism | Doc carousel |
| 49 | A tamper-evident audit log for LLM decisions, and why I bothered | Teardown | Text |
| 50 | When the judges disagreed, the system used to quietly fake consensus | Failure | Text |

## Asset 10 — the SEO → GEO lineage 🟢 GREEN

`SEO-Consultant` (Nov 2025) → `GEO-Consultant` (May 2026). Two repos, one
lineage, six months apart — and the second one measures itself while the first
does not. That gap is the **staying current** pillar with a commit history
attached.

**Out of scope:** `Law-Consultant`, `Policy-Consultant`, `Delivery-Consultant`
(Sep–Oct 2025) and `Bajaj-Brokers` (Jan 2026) are not GTM and are **cut from the
content plan** — no posts, no Featured slot, no mention. They still sit on the
profile as a GitHub history; they are simply not subjects.

The earlier draft built the reproducibility flagship on those repos ("I built the
same agent five times"). That was the wrong evidence. **The reproducibility proof
is your GTM record across verticals** — QSR/franchising, HR-tech, D2C dairy, a
B2B product and a B2B SaaS — which is all on-topic and considerably stronger than
five agents sharing a scaffold.

`GEO-Consultant` hard numbers: prompt expansion to 5–10 buyer angles · 2–5 runs
per variation · **annotation parsing, lossless by construction vs lossy regex** ·
async/semaphore concurrency capped at 10 · forced `tool_choice` so the search
actually happens · **~$0.15/keyword** · half a day → ~2 minutes · 30+ keywords
instead of 1–2 · stops at *drafted* emails, never sends.

`SEO-Consultant`: CrewAI flows, Streamlit, Serper, Pydantic — and **no
quantitative results in the README**. That is not a weakness to hide; it is the
before-photo for the "staying current" pillar.

| # | Post | Pillar | Format |
|---|---|---|---|
| 51 | Same GTM motion, five verticals: QSR, HR-tech, D2C, B2B product, B2B SaaS. What transferred. | R | Carousel |
| 52 | Annotation parsing vs regex — lossless by construction, not by measurement | M | Text |
| 53 | One query is an anecdote. Five runs is a ranking. | M | Text |
| 54 | Which domains do ChatGPT and Perplexity actually cite? | T | Carousel |
| 55 | $0.15 a keyword, and why it stops before sending | Cost | Text |
| 56 | My first agent shipped with no evals. Here is the before and after. | C | Text |

## Asset 11 — n8n orchestration 🟢 GREEN

`RB2B-Hubspot-Deanonymization-n8n`: 48 nodes · dedup by email → name+domain →
LinkedIn URL *in that order* · Clay called only for net-new (**~70% enrichment
cost cut**) · four-level routing tree (lead type → record exists → deal exists →
deal stage) · **zero duplicate contacts in 3+ months** · sub-hour AE notification
against next-business-day.

Framing line, straight from the README and better than anything I would write:
*"a visitor already in your CRM isn't a new lead — they're a buying intent moment
on an existing relationship."*

`GA-Agent-Optimizer-n8n`: four geo-specialist agents (India / US / MENA) plus a
master orchestrator · Claude Sonnet 4 · Windsor.ai · Slack Block Kit ·
recommendations tiered auto-executable / approval-required / CEO-level · 4 hours
→ 5 minutes weekly · **MENA Arabic at 1/8th the CPA of US Search** · **zero
silent failures in 3+ months** · ~$0.40 per run.

| # | Post | Pillar | Format |
|---|---|---|---|
| 57 | A visitor in your CRM is not a new lead | T | Carousel |
| 58 | 48 nodes, zero duplicates in three months — the dedup order is why | M | Text |
| 59 | Enriching only net-new accounts cut the bill 70% | M | Text |
| 60 | Four specialist agents beat one that knows everything | T | Carousel |
| 61 | MENA Arabic at one-eighth the CPA. Nobody was going to look. | T | Text |
| 62 | Tier your automations by who has to approve them | M | Carousel |
| 63 | Zero silent failures is a design choice, not luck | M | Text |

## Asset 12 — the curriculum 🟢 GREEN (content) · 🔴 RED (the documents)

Eight sessions teaching marketing from scratch. The syllabus and the *order* are
the interesting part — sequencing decisions reveal the model of the subject.
Unslotted; see `internal/open-questions.md` §0.

## Asset 13 — Virya.ai and iVedha 🟠 AMBER

**Virya.ai — B2B product. iVedha — B2B SaaS.** Run concurrently, by one person,
right now. Confirmed 2026-09-10.

**The comparison is the publishable half**, and it is a genuinely rare post: two
different business models, same operator, same eighteen-month toolkit. No client
names, no internal strategy, no colleagues, no numbers that identify an account.
The mechanism talk needs none of that.

Where the two motions actually diverge — this is the content, and it is all
sayable in the abstract:

| | B2B SaaS | B2B product |
|---|---|---|
| **Signal supply** | Product telemetry exists: activation, usage, in-app behaviour | Often none. You work entirely from external signal — filings, job posts, deployment footprint, tech stack |
| **ICP resolution** | Company + persona | Frequently site, facility or unit level. Multi-unit changes the whole list-building shape |
| **Who you enrich for** | The buyer persona | Operational owner *and* procurement *and* a technical evaluator, usually three different people |
| **What "intent" means** | Actionable inside a 30-day cycle | A signal that fires nine months before a decision is noise unless you can hold it |
| **Attribution** | Resolves at signup | Dies at the pilot boundary |
| **Content that works** | Category education | Cost of inaction, and comparison against the status quo |

The through-line, and the reason this is Act VI rather than a one-off: **the
mechanism transferred, the signal layer did not.** Deterministic gates, dedup
ordering, human-in-the-loop tiering, holdout measurement — all portable. The
thing that broke was assuming a signal source exists.

| # | Post | Pillar | Format |
|---|---|---|---|
| 68 | Running GTM for a B2B product and a B2B SaaS at the same time | R | Carousel |
| 69 | What transferred between them — the parts of the motion that did not care | R | Text |
| 70 | Where the identical playbook stopped working: no telemetry, no intent | R | Text |
| 71 | SaaS resolves at company + persona. A product resolves at site level. | M | Text |
| 72 | A signal that fires nine months early is noise unless you can hold it | M | Text |
| 73 | Attribution dies at the pilot boundary | M | Text |

## Out of scope — do not slot

Not GTM. Cut from the content plan entirely: `Law-Consultant`,
`Policy-Consultant`, `Delivery-Consultant`, `Bajaj-Brokers`.

The test for anything new: **would a Head of Growth read this and think "he could
do that for us"?** If the answer needs a bridging sentence, it is off-topic, and
posting it dilutes the Topic Authority fingerprint that carries everything else
(`01-linkedin-mechanics-2026.md` §2).

---

## How to convert an asset into a post

1. **Find the number.** Not the feature — the measurement. If there is no
   number, look for the failure instead; a failure is a measurement too.
2. **Find the caveat.** What is still wrong, unmeasured, or lucky. It goes in.
3. **Find the decision.** Every pipeline has one non-obvious fork. That is the
   post; the rest is context.
4. **Cut to one idea.** Asset 1 is eight posts precisely because it is not one.
5. **Check the publishability gate** above before writing, not after.
6. **Run the one-line test** from `00-positioning.md`.

## Replenishing the queue

50 posts is roughly four months at 3/week. The queue refills from work you are
already doing:

- Every debugging session that took more than an hour is a failure post.
- Every cost you measured is a cost post.
- Every time a source disagreed with itself, that is a post.
- Every rule you added that removed more errors than a model would have, post it.

Keep a running `drafts/queue.md` and append the line the moment it happens.
Reconstructing it on Sunday loses the specifics, and the specifics are the post.
