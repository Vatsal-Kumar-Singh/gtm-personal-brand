# GTM Marathon — the reference to check against before drafting

Two sources, both in `sources/`:

- `sources/GTM Marathon Full Deck.pdf` — 123 slides, 26 September 2026. Five
  sections: Positioning (Rajat Kharbanda), ICP (Akshay Doshi), Messaging
  (Udisha Misra), GTM Motions (Rishabh Ladha), AI GTM (Gautham Ramakrishnan).
- `sources/GTM Companion.md` — the organisers' own working distillation, with
  their verification notes attached inline.
- `sources/gtm-marathon-deck.txt` — extracted slide text, so the deck is
  greppable. Page numbers below are the PDF's.

**Why this file exists.** Post 7 drafted the argument as *"the same ad does both
jobs, only the reader changes."* That is wrong, and it would have taught people
to keep the creative and re-target it. The correct version — *the messaging is
the variable* — is on slide 63 of a deck that was sitting on disk. Checking it
would have caught the error before the render, not after.

**The rule: read the matching section below before drafting any post that
touches positioning, ICP, messaging, motion or AI GTM.** `tools/lint_draft.py`
requires every file in `drafts/` to carry a `**Marathon check:**` line naming
the section consulted, or the write is denied.

---

## 1. Positioning (deck p23–37)

> "Positioning is not what you do to a product. Positioning is what you do to
> the mind of the prospect." — Ries & Trout

**Three questions** (p24): who is this best for · what does it help them achieve
· why choose it over what they do today.

**Dunford's five** (p29–33): competitive alternatives (*including build it
internally — that is a real competitor, not a null answer*) · differentiated
capabilities · customer value · best-fit customers · market category.

**The failure mode named on p25:** every startup saying "AI-powered. Agentic.
All-in-one." If two competitor sites could swap logos unnoticed, that is not
positioning.

---

## 2. ICP (deck p43–57)

> "Your ICP is not a description of who buys. It's a decision about who you'll
> say no to." (p57)

**The progression** (p45) — each step is strictly narrower:

| | asks |
|---|---|
| **TAM** | who could possibly buy? |
| **ICP** | who is structurally a great customer? |
| **Persona** | who inside the account matters? |
| **Trigger** | why now? the event that starts the buying clock |

*"Mid-market SaaS" is a TAM statement. It becomes an ICP when you add buyer,
trigger and fit.* A customer pays you; a best-fit customer pays, stays, uses,
expands and refers.

**Two lanes** (p44): with customers, ICP is an **evidence** problem — mine CRM
wins, losses, churn for repeated economics, not interesting exceptions. Without
customers it is a **hypothesis** problem. *"A friend saying 'I'd use that' is not
evidence. A signed pilot or unprompted pain is."*

**SpotDraft, V1→V4** (p48–51): "CLM for mid-market" → "CLM for fast-growing tech
companies" (closed-won pattern: tech companies hiring their first in-house
lawyer) → same profile plus US/EMEA → formal qualification and triggers, after
*"not a priority" was the number one loss reason for eight straight quarters* →
zero tolerance on out-of-ICP deals. Also p51, what did not work: chasing the fast
yes, where early low-price deals became price anchors for years.

---

## 3. Messaging (deck p58–71) — the section post 7 needed

**The message recipe, six ingredients answering the buyer's three questions**
(p63). This is the frame to draft against:

| buyer asks | ingredients |
|---|---|
| **RECOGNITION** — is this me? | **WHO** has this problem · **PROBLEM** what would they call it |
| **MOTIVATION** — why now? | **TRIGGER** what changed to make it matter now · **OUTCOME** what do they want different |
| **CONFIDENCE** — can I believe you? | **APPROACH** how does your product help · **PROOF** what makes it believable |

**The check** (p69): find the *weakest* of the three first. That is where to
improve the message — not the headline.

**Teleportation** (p61), the compression of the whole section: the
product-manager version is "an AI-orchestrated spatial mobility platform
integrating quantum-state encoding…"; the messaging version is *"Flight today?
Get to Bengaluru airport in 2 minutes instead of 2 hours."* Recognition
(Bengaluru airport), motivation (2 minutes instead of 2 hours), confidence
(independently tested) — and the slide's own footnote: **confidence only works
when you can back the claim with evidence.**

**SilverSparro** (p62, p64): built AI video analytics on existing CCTV; the buyer
was a plant head with a productivity and safety mandate and no budget line called
"video analytics". *The product was video analytics. The message was productivity
and operational visibility.* Same product, message reframed to what the buyer is
accountable for.

**When the room goes quiet** (p68) — treat the objection as a diagnosis:

| they say | what is missing |
|---|---|
| "Not a priority." | the trigger, or the cost of waiting |
| "We can do this manually." | the outcome does not outweigh the workaround |
| **"We already have a tool."** | **your difference from the status quo is not clear** |
| "Send this to IT." | a stakeholder needs proof on risk or implementation |
| "Interesting — let's reconnect." | the next step is too big or too vague |

**One promise, different proof** (p65–67, p69): the promise stays constant across
product, marketing, sales, CS, leadership and partners. What changes per
stakeholder is the *proof and emphasis*, not the promise.

---

## 4. GTM Motions (deck p72–80)

Six motions: inbound, outbound, product-led, partner-led, event-led,
community-led.

**A channel decision answers four things** (p76): ticket size (human vs PLG vs
mix) · where the buyer already is (unaware of the problem, or aware and already
searching) · how long you can wait (content and SEO compound; outbound gives
signal in about three weeks) · what you can sustain yourself.

**Channel noise** (p75), three answers that give it away: *"We do a bit of
everything"* (no priority) · *"Outbound isn't working for us"* (no test) ·
*"We'll do content once we have time"* (no commitment).

**Focus** (p78): ~70% of learning from one channel. *Running three channels badly
is three experiments with no control.* The test is predictability — could you
hand the channel to someone else tomorrow and get the same result?

---

## 5. AI GTM / GEO (deck p~110–130, Companion §6)

**Mention vs citation:** a mention is your brand named; a citation is named *with
a link*, and that is what drives traffic. High mentions + high citations is the
goal. Low mentions + high citations is fragile.

**What to evaluate in content** — the Companion is explicit that this is a
checklist, not a verified description of how any engine scores: relevance ·
trust (consistency everywhere, not just your site) · topical authority ·
**extractability** (can a paragraph be lifted out and still make sense).

**Counter-intuitive** (Companion §6): a top-ranked SEO page is not necessarily
the most-cited AI page. A narrow glossary page can out-cite it.

---

## 6. How to use this without drifting

**Before drafting**, name the section this post touches and read it. Record the
check in the draft — the linter requires the line.

**Where the account agrees, say so and go further.** Post 6 (status quo) is p68's
*"we already have a tool"* row, extended: the session names the objection, the
post adds that the CRM has no field to record it. That is the right relationship
to this material — a shared premise and an extra step, not a restatement.

**Where the account disagrees, disagree out loud.** These are sessions by named
practitioners, not law, and the Companion says so itself: *"treat the guidance
below as session teaching, not universal law."* An unflagged silent difference
is the drift this file exists to stop.

**Every number in these sources is 🟡 at best.** The Companion marks several
figures *"as cited in-session; not independently verified"* — Superhuman's
22→33→58%, Owner.com's ARR, SpotDraft's 27% ACV, SilverSparro's 10–20%
productivity. If one reaches a draft it goes in `internal/claim-register.md` as
🟡 **with the source named in the post**, never asserted as measurement of this
account's own work. `internal/claim-register.md` already holds the rule; this is
where the figures come from.

**Do not borrow the case studies as if they were his.** SpotDraft, Superhuman,
Owner.com and SilverSparro are other people's companies. They are usable as
*attributed* illustration and never as this account's experience — the same line
that already governs Asset 3.
