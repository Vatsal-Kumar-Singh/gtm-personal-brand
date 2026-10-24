# Positioning — the wedge

The single decision everything else inherits from. Get this wrong and the
posting cadence, the keywords and the creatives all optimise the wrong thing.

## The market, honestly

GTM engineering is a three-year-old role with 3,000+ open postings and 205%
YoY growth. 69% of postings want Clay. Median salary $132K; 55% of roles are
mid-level (2–5 years). Freelance rates run $75–350/hr; new freelancers start
around $2–4K/mo retainers. Source and confidence: `internal/claim-register.md`.

So demand is real. But the **content** market is saturated in one specific way:
almost every GTM post on LinkedIn is a Clay table screenshot with an arrow on it.
The genre is "look what I automated."

Nobody is posting the second half of that sentence: **and here is the evidence
it is correct.**

## The wedge

> Connecting tools and building workflows is getting easier. Understanding the
> mechanism underneath is the real work — and the test is whether success
> reproduces across verticals and industries.

Short form: **mechanism over tooling; reproducible across verticals.**

Measurement is not the wedge, it is the *evidence for* the wedge — it is how you
know a mechanism generalised rather than got lucky once. Everything below about
holdouts, evals and calibration is in service of that claim, not the point
itself. The earlier draft of this file had it the other way round.

Older short form, still usable as a tagline where a single line is needed:
**GTM automation you can measure.**

Not "I build outbound systems." Everyone says that. The wedge is that you ship
GTM pipelines with the discipline of production software — holdout sets, eval
harnesses, precision/recall, deterministic-first architecture, cost ceilings —
and you publish the numbers, including the ones that look bad.

This is defensible for one reason that matters more than cleverness: **it is
already true of your work.** You are not inventing a persona.

And the second half of the wedge, which almost nobody has: **you have closed
revenue with it.** Measurement people usually have not sold anything;
closers usually have not measured. You are both, which is the rarest
combination in this market and the one that answers a hiring manager's real
question.

On the revenue side:

- 10+ enterprise deals at $4.5K ACV from a 4-channel outbound motion at a 2.3%
  response rate — about $45K ARR, and a US franchise/QSR foothold that did not
  exist before
- $255K intent-qualified pipeline from GEO-driven demand generation, $50K of it
  converted to SQLs
- 95%+ deliverability across 500+ contacts, because SPF/DKIM/DMARC were set up
  properly rather than assumed
- 8% reply rate on backlink exchange, 35–40 referring domains/week

On the engineering side:

- an ICP classifier measured on a 644-row labeled holdout (IN precision 0.971,
  recall 0.943, overall 0.986) with a 25/25 eval harness — and a calibration
  ECE of 0.267, which is *bad*, and you know it is bad
- a deterministic-first design where rules resolve ~99% and the LLM judge sees
  the ambiguous ~1% and is **allowed to abstain rather than guess**
- Python↔n8n parity checked 25/25 identical
- real unit costs ($0 LLM, ~$6 Apify) and a hard $15/run spend cap
- proprietary-signal pipelines nobody else has: state SOS registries, FDD
  franchise disclosure documents, frontline job-board counts
- a content pipeline with a claim-evidence register that refuses to publish an
  unsourced number
- an FDD pipeline that produced 20,000+ ICP-tiered contacts from public filings
  cross-verified against Secretary of State records
- an open-source LLM Council where five model families cross-judge and never
  same-family judge, built so that *"a model's self-confidence never becomes the
  system's confidence"*

Almost nobody in this niche can post that. Most of them cannot, because they
never measured. That gap is the whole position.

**And you are not aspiring to this role — you hold it.** You are a GTM Engineer
at a YC-backed B2B SaaS company, shipping the work above. Write from that.
Anything that hedges the title costs you the recruiter search
(`02-profile-seo.md` §2) and buys nothing.

## Why the contrarian half works

The feed is saturated with "AI agent does your prospecting." Your recurring
counter-position is:

> Most of your GTM stack should not be an LLM. Rules resolve the vast majority
> of rows deterministically, reproducibly and for free. Send the LLM the
> ambiguous remainder — and let it say *I don't know*.

That is contrarian, correct, cheap to demonstrate, and it makes the AI-hype
posts around it look unserious without you attacking anyone. It also happens to
be what a hiring manager wants to hear from someone who will own their data.

## Three audiences, one feed

You are writing for three buyers at once. Do not split the account — the
Topic Authority fingerprint punishes scatter. Instead, serve all three with the
same posts and vary only the call to action.

| Audience | What they need to believe | Their signal that it worked |
|---|---|---|
| **Hiring managers / founders** (full-time roles) | He can own our data layer and I won't have to check his work | Profile view → DM → interview |
| **Agency owners & GTM leads** (contract) | He can be handed a broken pipeline and return a measured one | DM asking "do you take contract work" |
| **Peers / other GTM engineers** (amplification) | This person is worth learning from | Comments in the first 90 minutes |

Peers are not the buyers, but they are the **distribution**. They are the ones
who comment early, and early comment velocity is what triggers expanded reach.
Write posts a peer would want to argue with; the buyers read the argument.

## Content pillars

Five pillars. Every post is one of them. Keep the ratio roughly as listed —
this is the Topic Authority fingerprint you are building.

**M. Mechanism (30%) — the pillar you own**
Why a thing works, not which tool did it. The gauntlet loop. Single-responsibility
agents beating one omniscient one. Annotation parsing, lossless by construction, where regex
got 60%. Dedup *order* being the reason the duplicate count is zero. Deterministic
gates resolving 99% so the model only judges the 1%. Never letting an agent grade
its own homework. Why models are systematically overconfident and why prompting
does not fix it.

Tool posts date in six months. Mechanism posts do not, and they are the ones a
hiring manager reads as evidence you could rebuild it somewhere else.

**R. Reproducibility across verticals (20%) — the proof nobody else has**
GTM run across five genuinely different verticals — QSR/franchising, HR-tech,
D2C dairy, a B2B product and a B2B SaaS. What transferred, what did not, and
why. This is the pillar that turns the thesis from an opinion into a track
record, and it is all on-topic.

An earlier draft leaned on the `-Consultant` repos ("the same agent pattern five
times, across SEO, GEO, Law, Policy, Delivery") as the proof here. Wrong
evidence: three of those domains are not GTM, so the post bought a stronger-looking
claim at the cost of the topic fingerprint. Those repos are out of scope
(`04-proof-inventory.md`). The GTM record is better proof anyway.

**T. Repo teardowns (20%)**
One post minimum per repo. Architecture, the non-obvious fork, the unit cost, the
failure. Real artefacts with real numbers attached.

**C. Staying current (15%)**
GEO/AEO, what changed underneath the discipline, and your own visible updating.
SEO-Consultant shipped with no evals in Nov 2025; GEO-Consultant reports recall
and cost-per-keyword by May 2026. Publishing that gap is worth more than pretending
it was never there.

**P. POV (15%)**
Your own thinking, on your own schedule. The teaching, the contrarian takes, the
essays. Status quo as the real competitor. *Which car were you driving before.*
Lead generation versus demand creation. Over-reliance on AI being the death of a
GTM engineer.

Position-and-market takes (what the role is, what the postings say) are useful
but not a pillar — at most one a fortnight. Most commoditised topic in the niche.

## The standing POV — validated judgement, at both altitudes

Set by Vatsal 2026-10-24. This is not one post, it is a position the account
returns to, and it is **as load-bearing as the ICP material**.

### The position

**Never let a model grade its own work. Stand up a separate judge, scoring
against a rubric a human wrote.**

A model marking its own homework returns the answer it already gave, with a
confidence number attached that means nothing. The fix is structural rather
than a better prompt: a second entity, a scorecard it did not write, and a
rule that the maker cannot be the marker.

### Why it is not a second topic — and why that matters now

The feed looks like it has two halves, the marketing one that argues about
ICPs and the engineering one that argues about trusting AI. To LinkedIn's
Interest Graph that reads as **topic scatter**, which `internal/post-performance.md`
records as the live explanation for out-of-network reach collapsing from 68%
to 20%.

They are not two positions. They are one claim at two altitudes:

> **Do not trust a judgement nobody validated.**

- **Marketing altitude.** A theoretical ICP: a persona reasoned into existence
  and never checked against who actually bought. That is post 2, and it cost
  five months of sequences.
- **Engineering altitude.** A model scoring its own output, or an annotator
  grading his own labels. That is post 12's caveat and proof-inventory row 39.

Same failure. The connecting thread has to be **said out loud in the posts**,
because the classifier cannot infer a link that is not in the copy. Naming it
is a positioning win and a distribution fix in the same sentence.

### The artefacts — three, one position

The reason this is the account's post rather than a generic AI-safety take:

| Altitude | Artefact | What it enforces |
|---|---|---|
| GTM | the 644-row holdout | a scored ICP, not a reasoned one |
| Content | `internal/claim-register.md` | no number ships unrated |
| Engineering | **the gauntlet loop** | `design_gauntlet.py` refuses a verdict where `creator_agent == judge_agent` |

The gauntlet loop is the one to promote. It is not a slide, it is a block, and
it has receipts: the separate judge caught a drawing arguing the inverse of its
own slide, a false claim inside the maker's own report, and a right verdict
reached through reasoning that did not hold. Logged in `out/verdict-passA-round*.json`.

### Cadence

`kb/08` already says a mechanism can be re-argued three times a year. Treat this
one that way: **roughly every six to eight posts, new angle, new artefact.**
Never back-to-back, and never immediately after a post that used it as a
caveat — post 12 spends the single-annotator line, so the thesis waits.

### Tagging — worth doing, easy to get wrong

Vatsal: *"won't hurt to also tag people who use it."* Correct, with limits,
because LinkedIn demotes tagging that reads as reach-farming and a tag implies
the tagged person endorses the post.

- Tag **only** people who have genuinely used the thing, or whose work is being
  cited in the post. Never for reach.
- **Two or three, maximum.** A wall of tags is the clearest spam signal there is.
- Give the tag a reason the reader can see: *"X has been running this on their
  own pipeline"* beats a bare name.
- Never tag someone into a post that criticises their tool, their employer, or
  their work. That is not engagement, it is an ambush.
- A tag is a request for someone's attention and their implied endorsement. If
  it would be odd to send them the post directly, do not tag them.

## What you do not post

- Clay table screenshots with no measurement attached. That is the saturated genre.
- Anything about iVedha's clients, internal decisions, or unpublished ForceNex
  material. **The MOM documents themselves never go anywhere** — they are marked
  for internal circulation and name colleagues and clients. The *ideas you taught
  in them are yours and are publishable.* See `internal/open-questions.md` §1.
- A named employer attached to a failure. Your own failures, freely; a
  campaign's poor result at a company that employs you, without the name.
- Generic career advice, motivational content, engagement bait, "agree?" posts.
- Any number you cannot source. Register it first.

## The one-line test

Before any post ships, it must survive this:

> Could a competent GTM engineer with no measurement discipline have written
> this exact post?

If yes, it is off-wedge. Add the evidence, the number, the failure, or the
abstention — or do not post it.
