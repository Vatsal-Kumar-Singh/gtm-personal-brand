---
name: byline
description: Write the supporting line under a headline, slide title or carousel card. Always searches for an idiom, fable or named effect before writing a plain restatement. Use whenever drafting a byline, subline, kicker, slide caption or pull-quote for the personal GTM brand.
---

# Writing a byline

A byline exists to make one proposition land in one line. Most bylines fail the
same way: they restate the headline in different words, which costs a line and
adds nothing.

**The rule: look for a figure before you write a sentence.**

A reader already owns *Procrustes*, *a broken clock*, *the cobra effect*. Using
one borrows meaning that is already built rather than constructing it from
scratch in twelve words. That is why a figure outperforms a restatement almost
every time.

## 1. Name the proposition first

One sentence, plainly, before any writing. *"We designed the ICP from reasoning
rather than evidence."* If you cannot state it plainly you are not ready to state
it figuratively, and reaching for a metaphor at this stage produces decoration
rather than meaning.

## 2. Search the register

`kb/10-figurative-register.md` — 156 figures, indexed by **what you are trying to
say** rather than by where the story came from. Start at the **Quick index**: one
line per proposition, straight to the best-fitting figure.

Six parts:

- **Part I — By proposition.** 24 sections, the working index. Wrong target ·
  accidental success · confident and wrong · the measure ate the thing · the
  number is too good to be true · copied the shape not the mechanism · knew the
  entry not the exit · each sees one part · effort that accumulates nothing ·
  good idea nobody can execute · already paid · the fix created the problem ·
  suppression spread it · evidence rejected · killed the source · counted it too
  early · argued about the easy part · destroyed by what we built · absurdly
  complex · is it still the same thing · technically true and misleading ·
  over-valued because we built it · one method beats many · gatekeeping.
- **Part II — By tradition.** Greek · Aesop · the epics · Panchatantra and
  Hitopadesha · Jataka · Chinese chengyu · Japanese · Hindi · Nasreddin ·
  Akbar–Birbal · Tenali Rama · African · Shakespeare. Use it to alternate on
  purpose.
- **Part III — Named laws and effects.** Alphabetical, 51 entries. These travel
  furthest: no gloss needed, and they carry a name and a date.
- **Part IV — Tales whose popular version is wrong.** Read before using any of
  them. See §6b.
- **Part V — Modern slang.** See §6b.
- **Part VI — Rules, banned list, shipped log, sources.**

The register records the material — figure, origin, what it actually means, what
it typically describes. It does not say which post to use it in. That blend is a
decision for the post in front of you, and the same figure will bend different
ways depending on what the post is arguing.

If nothing in the register fits, search for one before giving up. Greek myth,
the Mahabharata, Panchatantra, European folk tale, and named effects from
economics and engineering are all in scope. **Then add what you find to the
register** — the repository compounding is the point of having one.

## 3. Test the fit exactly

The failure mode is *approximately right*. A near-miss figure is worse than no
figure, because the reader spends their attention resolving the gap instead of
taking the point.

- Procrustes is **forcing reality to fit a model** — not "being wrong" generally.
- A broken clock is **accidentally correct** — not "occasionally lucky".
- Cargo cult is **copying visible form** — not "copying" in general.

Say the proposition and the figure's meaning out loud, one after the other. If
they are not the same sentence, keep looking.

## 4. Check it clears four gates

- **Glossable in a clause?** *"Abhimanyu learned how to enter the formation and
  never how to leave it."* Fourteen words, whole story. If it cannot be glossed
  that fast, it is the wrong figure for a post.
- **One per piece?** Two figures compete and the reader keeps neither.
- **Used recently?** Check the *In use so far* table. Do not repeat one inside
  the 12-week re-cut window (`08-content-calendar.md`).
- **Does it endorse something you don't mean?** Trojan horse implies deceit,
  Robin Hood implies theft is fine, Ekalavya carries caste weight. All usable;
  none accidentally.

## 5. Audience split

Readers are Indian and global in roughly equal measure. Greek figures and named
effects travel everywhere. Panchatantra and Mahabharata land hardest in India and
still work abroad **with the gloss attached**. Alternate on purpose rather than
defaulting to one tradition — a feed drawing only on Greek myth reads as
borrowed, and one drawing only on the epics narrows the audience.

## 6. When nothing fits, write plainly

This is a real outcome, not a failure. A plain line that is exactly true beats a
figure that is nearly right. *"We thought we knew what they wanted. They didn't
even bother telling us we were wrong."* — no figure, and it works, because the
second clause does something the first does not.

What a plain byline must never do is restate the headline. It earns its place by
adding the turn, the cost, the admission or the consequence.

## 6b. Slang, and tales whose popular version is wrong

Two parts of the register carry extra risk and have their own rules.

**Slang** (Part V): one per post, never in a headline, and **pointed at what you
are criticising rather than at your own results**. "Our ICP was delulu" is
self-aware; "my pipeline ate" is not. The register splits slang three ways —
current and low-risk, current but wrong register for this account, and dead. Read
which list a term is on before using it.

**Tales whose popular version is wrong** (Part IV): use the corrected version or
do not use it. On an account whose claim is that you check things, repeating a
myth as fact is the most expensive error available — and the true version is
always the better line anyway.

- Franklin caught the ambient field, not the bolt.
- Edison did not invent the bulb, he made it distributable.
- The quote about stealing was itself stolen, from T.S. Eliot.
- Jobs did not steal the GUI. Xerox took 100,000 Apple shares for the demos.
- Kodak did not bury the digital camera; the failure was later and duller.
- New Coke's research was real and rigorous, and answered the wrong question.
- Blockbuster's "laughing" is one memoirist's detail, repeated as fact.

**Where the record is genuinely contested, say so.** Hawthorne barely survives
reanalysis. Zeigarnik does not replicate. Historians dispute whether Franklin
flew the kite at all. One hedging clause costs nothing and is the entire
differentiator.

## 7. Banned

Not figures, filler: moving the needle · low-hanging fruit · boiling the ocean ·
north star metric · 10x · secret sauce · game-changer · the 80/20 of anything ·
"it's not X, it's Y" as a construction.

And do not assert a folk belief as fact. The boiling frog does not happen. If the
image is worth keeping, say *the story goes*.

## 8. Log it

Add a row to the *In use so far* table in the register whenever a figure ships:
post, figure, **date**, the line as published. `tools/lint_draft.py` reads that
table and blocks any draft reusing a listed figure until the date shows the
12-week window has cleared. An undated row blocks the figure indefinitely rather
than failing open, so the date is not optional.

## 9. The gate

None of the above is on trust. `tools/lint_draft.py` runs as a `PreToolUse` hook
on every write to `drafts/` and `out/` and **denies the write** on: a myth
asserted in its popular form, a contested effect stated as fact, banned filler,
a dead or wrong-register slang term, more than one slang term, slang in the
headline, a figure reused inside the window, or a number absent from
`internal/claim-register.md`.

Run it directly while drafting:

```
python tools/lint_draft.py drafts/your-post.md
```

If a rule is wrong, change `tools/rules.yml` deliberately — do not write around
it. The selfcheck ties that file to the register, so the two cannot drift.
