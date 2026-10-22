---
name: human-voice
description: Make a draft read like Vatsal wrote it rather than a model — the six measured tells, the aphorism-density trap, and the de-polishing moves. Use before shipping any caption, post, byline or slide copy for the personal GTM brand, and whenever a draft is flagged as high-AI, reads corporate, or fails tools/voice_check.py.
---

# Writing in his voice, not a model's

Flagged by Vatsal on 2026-10-14: the captions were scoring high on AI detection
and risk being throttled by LinkedIn. A throttled post was not published, so
this is a distribution problem, not a style preference.

**The thresholds in this file are measured, not chosen.** They come from
`out/post-03.txt` — a caption he wrote himself, which out-reached every post
since — against the captions I wrote for posts 8, 9 and 10.

Run `python tools/voice_check.py --calibrate` to see the numbers. `lint_draft.py`
**blocks** a draft that fails, so this skill is how you pass, not whether you
have to.

---

## The one that matters most: aphorism density

Five measures missed the real tell. An AI-detection pass found it:

> The main issue isn't vocabulary or grammar. It's the density of polished,
> memorable sentences. Nearly every paragraph contains a line that could stand
> alone as a quote. Real people write like that sometimes, but when every
> section does it, the result can feel assisted.

**His post 3 has two quotable lines. My post 11 had four. Post 6 had nine.**

A person lands one good line a post, because they are telling you something and
one bit happens to come out well. A model lands one every paragraph, because
every paragraph is being optimised. The individual sentences are *good*. That
is exactly the problem.

**Rule: keep one. Cut the rest to plain description.**

The signature to hunt for is a short sentence, no first person, general claim in
the present tense:

```
✗ "A thing nobody dares edit is dead whether or not it's still running."
✓ "I ended up not really wanting to touch it at all."

✗ "An agent without evals isn't an agent you haven't measured yet.
   It's an agent whose behaviour is defined by whoever last touched the prompt."
✓ "Without evals I was basically trusting whoever had edited the prompt last.
   Including myself."
```

The fix is usually the same move: **put yourself back in the sentence.** An
aphorism is a claim about the world; an observation is a claim about what
happened to you. The second one cannot be screenshotted as a LinkedIn platitude,
which is why it reads as real.

---

## The six measured tells

| Tell | His post 3 | My posts 8–10 | Gate |
|---|---|---|---|
| contractions / 100 words | 1.4 | **0.0** | floor 1.2 |
| sentence-length stdev | 8.1 | 4.8–5.7 | floor 6.5 |
| longest sentence | 36 words | 22–25 | floor 30 |
| tricolons | 0 | 2 | max 1 |
| "isn't X, it's Y" | 0 | 0–1 | max 1 |
| signposts | 0 | 1–2 | max 0 |
| aphorisms | 2 | 4–9 | max 2 |

**Contractions.** Four thousand characters without one. He writes *it's, didn't,
that's, wasn't, you're*. Write those. This is the loudest signal and the
cheapest fix.

**Rhythm.** His longest sentence runs 36 words and wanders through three commas.
Mine capped at 22–25 — clipped, balanced fragments, every one the same length.
**Let one sentence run long and slightly messy.** A clause that doubles back, an
aside nobody asked for, a "which everyone treats as the annoying bit" in the
middle. That lumpiness is what a model will not produce.

**Tricolons.** Three short sentences in a row, same shape. "No set of cases. No
score. Nothing that would have told me." Once a post is human. Twice is a
pattern. Join them with commas instead — it is also how you would say it aloud.

**Signposts.** "Here is the part nobody says." "Here is why it matters." "The
part worth arguing with." Nobody talks like this. Delete the sentence; the next
one works fine on its own.

---

## Never invent the concrete detail

The detection pass asked for one concrete consequence — a real regression, a
change he could not evaluate — and added **"provided it actually happened."**

That is a hard line. A specific-sounding detail is the single strongest
authenticity signal, which is exactly why inventing one is fabrication in his
voice about his own work. `internal/claim-register.md` exists to stop this.

**Ask him for the real detail.** Leave a marked gap in the draft and say what
you need. A caption with a visible `[ ← concrete consequence goes here ]` is
honest; one with a plausible invented failure is not.

---

## The figure is the exception, and it has its own rules

A borrowed figure is *not* an aphorism, and it does not count against the
density ceiling — it is the one place a memorable line is earned, because the
reader already owns it.

Before writing a plain sentence, run the **`byline`** skill and read
`kb/10-figurative-register.md`. Its rules bind here:

- **One per piece.** Two figures compete and the reader keeps neither.
- **Test the fit exactly.** *Approximately right* is worse than nothing.
- **Glossable in a clause**, or it is the wrong figure.
- **Alternate traditions on purpose.** Post 9 used an English nursery tale, so
  post 10 went to the Indian blind men. A feed drawing only on Greek myth reads
  borrowed.
- **Log it in kb/10's *In use so far* on the day it ships**, with the date. An
  undated row blocks the figure for ever, and a missing row means the 12-week
  re-cut window is not protecting anything.

A figure also solves the density problem rather than adding to it: it front-loads
the one memorable thing, which buys you permission to write plainly afterwards.

---

## Generic AI patterns to kill on sight

These are not measured by the gate. They are measured by anyone reading.

**Openings.** Never open on enthusiasm or on what the post is about.

```
✗ "Today I want to talk about why evals matter."
✗ "I'm excited to share what we learned."
✓ "My first agent project went to production without a single eval."
```

**Vague claims.** Every claim gets a number, a name, or a caveat — and the
number has to exist in `internal/claim-register.md` first.

```
✗ "This dramatically improved our results."
✓ "2.3% reply rate, on a list I built from public filings."
```

**Buzzword soup.** leverage · seamless · robust · best-in-class · game-changing ·
unlock · empower · revolutionise · cutting-edge · synergy. Also on the banned
list in `kb/10`: moving the needle, low-hanging fruit, north star metric, 10x,
secret sauce, paradigm shift.

**Hedging.** "might potentially", "could possibly", "some would say". Either
verify it or own the uncertainty in plain words. The caveat IS the content on
this account — say the real limit instead of softening the claim.

**Generic transitions.** "Let's dive in", "without further ado", "at the end of
the day". Just start the next line.

**Robotic lists.** A list of abstract nouns is a list of nothing.

```
✗ Enhanced productivity · Improved efficiency · Better collaboration
✓ Comparison language. Seat counts. A named competitor. A second visit.
```

**Formality tics.** utilize → use · in order to → to · at this point in time →
now · prior to → before. Cut *very, really, quite, actually* unless the sentence
dies without them.

---

## Order of work

1. **Write it badly and honestly first.** Get the real thing down, including the
   bits that make you look bad. The admission is the asset on this account.
2. **Look for a figure** — `byline` skill, `kb/10`. One, or none.
3. **Cut to one aphorism.** Find every quotable line. Keep the best. Rewrite the
   others as what actually happened, with you in the sentence.
4. **Put the contractions back in.** Read it aloud; wherever you would say
   "didn't", write "didn't".
5. **Break one sentence open and let it run long.** Add the aside.
6. **Ask him for any concrete detail you do not have.** Do not invent it.
7. **Run the gates.**

```bash
python tools/voice_check.py --calibrate      # see the numbers
python tools/lint_draft.py drafts/<file>.md  # blocks on voice, figures, claims
```

---

## Self-check, in his terms

1. Would he say this out loud, to one person, in a pub?
2. How many lines could be screenshotted on their own? More than one is too many.
3. Is there a contraction in the last three sentences?
4. Is there one long messy sentence anywhere in this post?
5. Is every number in the claim register, with its caveat attached?
6. Did I invent any specific detail? If yes, cut it or ask him.
7. Could this paragraph appear under anyone else's name? Then it is not his.

---

## Note on this skill being live

Project skills stay dormant if the session opened somewhere other than the repo
root. If this file is not firing, check the working directory — `cd` mid-session
does not fix it.
