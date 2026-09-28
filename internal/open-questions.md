# Open questions

Internal. Things this KB could not settle without you. Ordered by how much they
block the work.

## 0. The MOM documents — RULED, do not relitigate

**Do not put the MOM PDFs on the profile, in Featured, or in a post.** Vatsal
asked to; this is the one part of that request that should not be actioned as
stated. All three are stamped *For internal circulation*, name a colleague
(Raunak) and a client service line (ForceNex / iVedha), and the 19 Aug minutes
record that four shared documents — sales deck, brand book, competitor analysis,
market research — are **confidential and to be kept private**. Publishing
meeting minutes that say that is a bad look precisely to the people evaluating
whether he can be trusted with their data.

**The ideas in them are a different matter and they are his.** Confirmed
2026-09-10: those sessions were him **teaching Raunak marketing from scratch** —
it is his curriculum, not a client's material that he happened to minute. The
teaching is original, unusually good, and completely publishable once separated
from the wrapper that names people and accounts:

- Status quo, not competitors, is what you lose to
- *"Which car were you driving before?"* as a single qualifying question
- The three mindsets: ICP, salesperson, tech team
- Lead generation vs demand creation, and that the same ad can be either
- TOFU/MOFU/BOFU as buying intent rather than topic, and that models
  keyword-match it wrong
- The four mechanisms of LLM overconfidence
- Generator + judge, never same-agent self-grading, never same-family judging
- AI slop and design homogenisation; minimalism as the counter
- *Over-reliance on AI is the death of a GTM engineer*

`kb/08-content-calendar.md` builds eleven posts out of that list. Rule: **the
idea travels, the document does not, and no colleague or client is named.**

**The curriculum itself is a content asset** and it has not been slotted yet.
"I taught someone marketing from scratch in eight sessions — here is the syllabus
and the order I taught it in" is a strong post, and a strong *carousel series*,
because the sequencing decisions are the interesting part. It also demonstrates
the reproducibility thesis from a different angle: if you can teach it, it
generalises. Worth a Week 9–10 slot.

Also unresolved and worth a sentence to himself: the 2,000-email near-zero-reply
campaign is the best failure post available, but the failure belongs to an
employer's campaign. Tell it as *a campaign I ran*, no company name.

## 1a. The availability line — RESOLVED, 2026-09-10: **run it**

He has decided to signal availability publicly while employed at Virya.ai and
iVedha. Decision made; do not relitigate it. What follows is how to run it well,
not whether to.

**Three separate switches, and they carry very different risk:**

| Switch | Visible to | Risk | Setting |
|---|---|---|---|
| LinkedIn "Open to work", **recruiters-only** | Recruiters, never your network | None | **On, permanently.** Free inbound, invisible to colleagues |
| **About-section line** | Everyone who opens the profile | Low | **On**, framed as contract capacity |
| **In-post line** | Everyone in the feed | Real — colleagues at both companies see it | **On, fortnightly, from week 5** |

**Frame it as contract capacity, not job-seeking.** *"I have room for one project
this quarter"* reads as a practitioner with a side practice — normal, and it
costs nothing with recruiters, who search rather than browse. *"Open to new
opportunities"* reads to two current employers as one thing only. Same inbound,
materially different exposure.

**Not before week 5.** The line works because evidence precedes it. In week 1 it
is a job hunt with a content strategy attached; by week 5 there are sixteen posts
of proof above it and the same sentence reads as scarcity.

**Woven, not appended.** A fact about your situation beats a call to action:
*"I have been building this for a B2B product and a B2B SaaS at the same time,
and I have room for one more project this quarter."* That is a sentence in a
post. *"DM me if interested 👇"* is an advertisement.

Cadence and wording: `kb/07-conversion.md` §3.

## 1b. The iVedha boundary — still open on one point

The ForceNex content engine is a live workstream at iVedha, and this account
posts publicly about GTM and content engineering under your own name.

**Settled:**

- Post under your own name and title. Posting as a current employee about
  your own discipline is normal.
- The generalised architecture is publishable; iVedha/ForceNex specifics are
  not (`kb/04-proof-inventory.md`, Assets 5 and 13). The leadership rulings in
  `ivedha-kb/internal/decisions-log.md` outrank this whole repo — if anything
  there touches external publication, it wins.
- Availability line: on, per §1a.

**One action item, and it is a real one:**

> **Check whether either contract restricts outside paid work.** Path B in
> `kb/07-conversion.md` — contract projects — assumes neither does. Two
> concurrent employers means two contracts to check, and a moonlighting clause
> is common enough to be worth ten minutes.

Nothing in the calendar is blocked by this. It blocks **accepting money**, not
posting. Check it before the first paid engagement, not after.

## 2. Clay — RESOLVED, 2026-09-09

Earlier draft of this file treated Clay as a gap. It is not. The résumé shows
Apollo + Clay enrichment on the FDD pipeline (10,000+ ICP-tiered contacts) and
Clay personalisation on the 2,000-email campaign. You have real hours.

Put Clay in the headline, the About stack line and Skills without hedging.

The post that was proposed as a fix is still worth writing on its own merits:
*"I built the same ICP classifier twice — once in Python, once in Clay. Here is
where each one won."* Nobody has posted that comparison and it plays to both
audiences at once. It is now an opportunity, not a remedy.

## 3. The renderer needs a personal brand config

`kb/05-tool-stack-free.md` §2 relies on `linkedin-content-engine` for creatives,
but its brand config is the client's. Needed before the first document post:

- `engine/config/brand.yaml` for your personal brand — palette, type, logotype
- a 4:5 1080×1350 carousel template (the engine's current templates are cards)
- a decision on whether personal creatives live in that repo or this one

Guess: a `brands/personal/` config in the engine, drafts and specs here. Not
settled.

## 4. Identity — RESOLVED except the LinkedIn URL

**Vatsal Kumar Singh.** GitHub `github.com/Vatsal-Kumar-Singh`, git config
matches, personal email `vatsalarjun14@gmail.com`.

One thing left: the LinkedIn vanity URL is
`linkedin.com/in/vatsal-kumar-singh-000335260` — the trailing digits are the
default LinkedIn assigns when the clean handle is taken. Claim
`linkedin.com/in/vatsalkumarsingh` or a close variant if free. Thirty seconds,
and it is what appears in every résumé, signature and search result.

Use the **personal** email on the profile, not the work one. A work address on a
profile that signals availability tells the wrong person the wrong thing.

## 5. Employers — RESOLVED, 2026-09-10

| Role | Dates |
|---|---|
| **Virya.ai** — B2B product | current |
| **iVedha** — B2B SaaS | current |
| Peoplebox.ai (YC'22) — GTM Engineer | **01/2026 – 06/2026** |

Two concurrent current roles across two business models is the vantage point Act
VI is built on, and it is rarer than any single result in the plan.

**Action:** the résumé still says Peoplebox `01/2026 – Present`. Close it at June
on both the CV and LinkedIn, and lead Experience with the two current roles.

**Worth noticing, because it changes how the numbers read.** Everything at
Peoplebox happened in **six months** — 10+ enterprise deals at $4.5K ACV, ~$45K
ARR, the FDD → 10,000-contact pipeline, $255K GEO pipeline, 95%+ deliverability —
*while finishing a final semester*, graduating that May. Stated as a six-month
stint those numbers are considerably more impressive than they look spread across
an open-ended "Present". Put the dates on it; do not hide the compression.

That is also a post: **what a GTM engineer can stand up in six months from a
standing start.**

## 5. Where the skills should live

They are project-scoped at `.claude/skills/` here, matching the pattern in
`ivedha-kb` and `linkedin-content-engine`. That means they load when you work in
this directory. If you want them everywhere, copy to
`~/.claude/skills/` alongside `build-state-sos-*` — but then the KB paths inside
them need to be absolute. Left as-is deliberately.

## 6. Untested assumptions in this KB

Recorded so they are not mistaken for findings:

- That document posts will outperform text **on a small personal account**. The
  benchmark data is business pages. `kb/01-linkedin-mechanics-2026.md` §5.
- That peers commenting early is what drives buyer reach. Plausible mechanism,
  unmeasured on your account.
- That the "correctness" pillar has an audience at all. It is genuinely
  differentiated, which also means unproven. If pillar 1 is flat after six weeks
  while teardowns land, the wedge needs re-cutting toward pillar 3 or 4 —
  which are also true of you, and less lonely.
- That three posts a week is sustainable alongside a full-time job and the
  Frontline recovery run. It is the most common failure point in this plan.
