# The content system — archetypes, cadence, the weekly loop

`00-positioning.md` fixes *what* you talk about. This is *how a post gets made*,
repeatably, in the hours a working week actually leaves you.

## 1. Seven post archetypes

Every post is one of these. Pick the archetype before writing a word — it
determines the structure, and structure is most of the difficulty.

**1. The measured result** *(pillar: correctness)*
A number from your own work, with its method and its caveat.
> *644 engagers → 34 in-ICP prospects. IN precision 0.971. Here is the holdout
> I built to know that, and here is the part of it that is still wrong.*
The caveat is not modesty, it is the credibility mechanism. Everyone posts the
0.971. Almost nobody posts the ECE of 0.267 sitting next to it.

**2. The teardown** *(teardowns)*
One pipeline, drawn. Architecture, the decision at each node, unit cost, what
broke. Best format: document carousel, 8–12 slides.

**3. The contrarian mechanism** *(deterministic-first)*
A common practice, why it is wrong, what to do instead — argued from a build,
not from a vibe.
> *Your ICP classifier should not call an LLM 644 times. Rules resolve 99%.
> Send the model the 1% and let it abstain.*

**4. The failure post** *(any pillar)*
Something that broke, the diagnosis, the fix. The full C: drive that silently
killed a Playwright run. The gate that could never fire because another gate
satisfied it. **These are the highest-trust posts you can write** and the ones
your competitors structurally cannot, because they did not measure and so never
found out they were wrong.

**5. The proprietary signal** *(signal engineering)*
A data source nobody in the feed is using, and what it tells you. FDDs. State
SOS registries. Frontline job counts as a hiring-velocity proxy.

**6. The cost post** *(deterministic-first / teardowns)*
What a run actually costs. $0 LLM, ~$6 Apify, a $15/run hard cap. The GTM feed
is silent on unit economics and every buyer cares.

**7. The market read** *(position — use sparingly, ≤1 per fortnight)*
What the postings say. 69% want Clay. 30% want Python. What that means for
someone deciding where to spend a weekend.

## 2. The hook

65% of readers never click "see more." The first two lines are the post.

- **Under ten words on line one.** It must do two jobs: stop the scroll, and
  tell the right person this is for them.
- **The subject word goes in line one** — Topic Authority reads the copy
  (`01-linkedin-mechanics-2026.md` §2).
- **The explicit formulas are burnt.** "Unpopular opinion:", "Here's what nobody
  tells you", "Let that sink in", "🚨". They read as a tell in 2026. Use the
  underlying lever — specificity, a number, a concession, a named mistake — not
  the announcement that you are about to be interesting.

Openings that fit this account, because they are true of it:
- A bare number with a unit: *"0.971 precision. And a calibration error of 0.267."*
- A concession: *"I shipped an ICP list I could not defend."*
- A cost: *"That run cost $6."*
- A named mistake: *"Two of my tests passed while the thing they named went unprotected."*
- A refusal: *"I did not use an LLM for 99% of this."*

## 3. Structure after the hook

```
Hook (1–2 lines, subject word present)
↓ single line break
The situation — concrete, 2–3 lines
↓
The mechanism — what you did and why, 3–6 short lines or a tight list
↓
The number — with its qualifier attached
↓
The caveat or the failure — one line, non-negotiable
↓
The ask — a question a peer would actually answer
```

Formatting: one idea per line, blank line between blocks, no walls of text, no
emoji bullets, no `✅` grids. No external link in the body — first comment or
nowhere.

**Length: 1,300–2,000 characters for a text post, aim 1,500.** Carousel captions
are a different job at 150–300 characters. The full spec, per format, is in
`08-content-calendar.md`.

## 4. Weekly operating loop

Three posts a week and daily commenting, on a real job. ~4.5 hrs/week.

| When | Minutes | Do |
|---|---|---|
| **Sun** | 60 | Pick 3 posts from the queue (`04-proof-inventory.md`). Draft all three in one sitting — batching is what makes this survivable. |
| **Sun** | 30 | Render creatives for the one document post. |
| **Mon/Wed/Fri** | 5 | Publish. Then **stay 45 min** and reply to every comment with a fact. |
| **Daily** | 20 | 10–15 comments on target accounts (`06-engagement-map.md`). Substantive; a comment is a micro-post. |
| **Fri** | 20 | Log the week in the tracker. Note which archetype and hook won. |

Non-negotiables: **publish on the schedule even when the draft is a 7/10**, and
**never skip the 45 minutes after posting** — early comment velocity is worth
more than draft polish (§1 of the mechanics file).

## 5. Format allocation per week

Given documents are the top-performing and second-least-published format, and
you own a renderer:

- **1 document carousel** (teardown or measured result) — your arbitrage
- **1 text post** (contrarian mechanism, failure, or cost)
- **1 text + single image** (a chart, a diagram, one screenshot with a number on it)

Video: not yet. It is a 6.00% format and a large time cost, and your
differentiation is legible in text and diagrams. Revisit at month four.

Carousel specs: **1080 × 1350 (4:5 portrait)**, PDF, **8–12 slides**. Portrait
takes the most vertical space on mobile, which is a dwell-time lever. Cover
slide must carry the argument on its own — it is what appears in the feed.

## 6. Things to start later, deliberately

Not now. Listed so they stop feeling like open questions.

- **Newsletter** — needs a reliable weekly output first. Month 3+. When it comes,
  it is the strongest owned-audience asset LinkedIn gives away.
- **Company page for the agency** — after inbound exists, not before. It will
  inherit nothing from an empty personal profile.
- **Video** — month 4+, and only if a teardown genuinely needs motion.
- **Cold outbound to prospects** — content first. Outbound backed by a visible
  body of work converts at a completely different rate.

## Sources
- Windmill Growth, formats that drive revenue 2026 — https://windmillgrowth.com/blogseo/linkedin-content-formats-that-drive-revenue-2026
- Oktopost, LinkedIn carousel best practices — https://www.oktopost.com/blog/linkedin-carousel-pdf-best-practices/
- Postiv, LinkedIn carousel size 2026 — https://postiv.ai/blog/linkedin-carousel-size
- Lilach Bullock, LinkedIn content strategy for founders — https://www.lilachbullock.com/linkedin-content-strategy-for-founders/
