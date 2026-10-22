# The creative process, and the scorecard it is judged against

Handed to **both** agents in the design gauntlet — the one that creates and the
one that judges. They must be different entities; `tools/design_gauntlet.py`
refuses a verdict whose `creator_agent` equals its `judge_agent`.

Everything here was learned by getting it wrong in front of Vatsal. The section
at the end lists each correction and what it cost, because a rule without its
scar gets argued away.

---

## The order of work — do not reorder it

**1. Write the content first.** The content is the narrative. The drawing is a
visual helper. A slide's copy is never trimmed to suit a picture, and a picture
is never chosen before the sentence it serves exists.

**2. Look for a figure before you write a plain line.** `kb/10-figurative-register.md`
holds its figures indexed by *what you are trying to say*. Check for a
semblance — metaphorical, anecdotal, or a named effect that carries the same
shape. Use `.claude/skills/byline/SKILL.md` for how to test the fit: the failure
mode is *approximately right*, and a near-miss figure is worse than none because
the reader spends their attention closing the gap instead of taking the point.
Writing plainly is a legitimate outcome. Forcing a figure is not.

**3. Then look for a doodle.** `python tools/design_gates.py <spec> --rank`
scores all ~120 drawings against that slide's words. Choose from the top three.

**4. If nothing fits, draw one and add it to the catalogue.** Do not force the
nearest miss — a wrong drawing is worse than a blank margin. New drawings go in
`doodles/*.py` with the `@doodle` decorator, a `depicts` that describes what is
actually on the page, and a `figure=` link if it draws a `kb/10` entry.

**5. State the reason on the slide.** Every drawing carries a `why:` naming what
the drawing shows AND what the slide claims, and explaining why one carries the
other. No exemptions.

**6. Hand it to a different agent to judge.** Not the one that drew it.

---

## The scorecard

### The drawing against the slide

| | |
|---|---|
| **C1 Same claim** | The drawing depicts the slide's actual claim, not one adjacent to it. A slide about what lead-gen copy *assumes* illustrated with a price tag meaning "somebody sells this data" is adjacent, and adjacent is a fail. |
| **C2 Layman read** | Someone who has never seen this catalogue reads it the way the `why:` says. The author knows the figure; the reader sees a shed. |
| **C3 A reason, not a label** | The `why:` explains; it does not restate the slide with the drawing's name attached. |
| **C4 No contradiction** | Nothing in the drawing contradicts the slide, the thesis, or another slide. Includes: the registered `depicts` must describe what is actually drawn. |
| **C5 Carries its own weight** | The drawing says something the words do not. If the heading states it, the drawing is a duplicate and should be cut. |

### The marks

- **Red lands ON the thing it judges.** A ring round the chosen one, an X through
  the discarded one. Red never draws substance. Red floating near something is
  wrong.
- **A card with lines on it means "the message."** Do not repurpose it.
- **Positional conventions hold across the whole deck.** The offer card sits
  above the problem card wherever both appear. A mark that means one thing on
  one slide and another thing three slides later is a defect, even if each
  reading is fine in isolation.
- **Faces: sad is X for eyes, happy beams.** A ruined figure gets two crossed
  strokes where the eyes were; a figure that came out well gets a smile and
  rays off the skull. Catalogue-wide, set by Vatsal on 2026-10-06, and it is
  **free** — `_head(…, mood="sad")` and `mood="happy"` in `doodles/catalogue.py`
  draw it, so any new figure inherits it by calling the helper rather than
  rolling its own face.

  The reason is feed size. A dot with a downturned mouth is a dot at 20px; two
  crossed strokes survive. This is the same discipline as the red rule — the
  mark has to be legible at the size it ships, not at the size it is drawn.

### The device worth reaching for

**The delta.** Draw the same scene twice and change exactly one mark. The reader
does the work of spotting what moved, and what moved *is* the argument. One frame
can only assert that a thing exists; the delta between two frames is the noticing.
Use it whenever the claim is about **a change in attention rather than a change in
the world**. `same_crack_now_named` is the worked example, and it is the first
drawing on this account Vatsal called a real success — after three single-frame
attempts at the same slide failed.

### Covers count

Cover and closing slides are judged on the same five criteria as body pages. Most
of the worst findings in this deck's history were on covers and closers, because
they are where a drawing is most likely to be chosen for decoration.

---

## Enforced by construction

A check you can choose to skip is not a check. These are mechanical:

| Gate | Refuses |
|------|---------|
| `tools/design_gates.py` | a doodle outside the top 3 of the catalogue ranking with no bridging `why:`; a `why:` that names neither side; ink outside its own viewBox; overflow; collision; contrast; type below feed-legibility; orphans |
| `tools/doodle_gates.py` | a drawing that is clipped, blank, a blob at feed size, captioned with the object instead of the point, or untagged |
| `tools/marathon_gate.py` | a draft with no verbatim, page-checked citation of `kb/11-gtm-marathon.md` |
| `tools/design_gauntlet.py` | a deck with no independent verdict for these exact bytes; a verdict whose creator and judge are the same entity; any slide marked `replace` |
| `tools/lint_draft.py` | myths in their popular form, banned filler, unregistered numbers, a figure reused inside its 12-week window |

Verdicts are **per slide**, fingerprinted on that slide's spec block and rendered
PNG. Change one slide and only that slide needs re-judging. That is a token
decision as much as a correctness one — whole-deck verdicts meant six rounds each
re-graded slides that had already passed twice.

---

## What this cost to learn

Each of these is a correction Vatsal made, most of them more than once.

| Correction | What I did instead | What it cost |
|---|---|---|
| "Enforce by construction, not recommendation" | Built a lexical gate I could satisfy myself | Asked four times before a separate agent existed |
| "A separate agent judges" | Built a judge, but stayed the creator | Asked three times; self-grading one level up |
| "The content is the narrative, doodles are a visual helper" | Picked drawings that restated headings | Slide 2 traced its own heading and shipped |
| "The images make no sense with the content" | Assumed lexical overlap meant coherence | `price_tag` ("somebody sells this data") on a slide about copy assumptions |
| Every drawing states its reason | Exempted drawings that shared a word with the slide | A drawing whose `depicts` claimed two people shipped with one drawn — nobody had to argue it earned the slide |
| The `depicts` must match the artwork | Left it stale after redrawing | Four separate failures, twice caught only by pixel measurement |
| "Use the lightbulb for eureka" | Drew radiating lines | Read as surprise, not as an idea |
| "Make it read human / do not pad" | Padded to hit `kb/08`'s 1,300-char floor | A paragraph that existed to reach a number |
| Consult GTM Marathon before drafting | Drafted from memory | Post 7 argued the *opposite* of deck slide 63 — the same ad with a different reader, instead of a different sentence. It would have taught people to keep the creative and re-target |
| Offer design options before building | Presented finished artwork | Post 4's cover rejected three times, three full render cycles |
| Draw a line on cost | Re-judged every slide every round | Six rounds at ~100–300k subagent tokens each; hit the account rate limit |

**The pattern in all of them:** I checked the thing I could check cheaply and
called it the thing that mattered. Lexical overlap is not coherence. A string
being present is not a source being read. A judge I choose to run is not a judge.
