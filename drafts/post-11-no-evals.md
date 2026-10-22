# Post 11 — my first agent project shipped with no evals

**Marathon check:** ai gtm · p122 · "AI does the work. Humans own the judgment."

The deck's WHERE AI STOPS slide splits the work: AI takes research, first
drafts, enrichment, scoring and routing; humans keep the judgment. Shipping
without evals is exactly the line being crossed, and not deliberately — nobody
decides to hand over judgment, you just never build the thing that would have
kept it. The post is that slide from underneath.

**Figure check:** none · this is a first-person admission, and a borrowed fable
puts distance between the reader and the confession. Considered: *waiting by
the tree stump* (treating a one-off as a method) and *the frog in the well*
(a worldview bounded by a small sample). Both are close and both would have
made it a lesson about somebody else. *A broken clock* is the nearest exact
fit and is blocked anyway — post 3 holds it in the re-cut log with no date.

Archetype **4, failure** — `kb/03-content-system.md` §1. Calendar **Week 3,
Mon 28**. Proof inventory row 56. Format **text**. **Act II**, forest green —
the book opens here: posts 11 to 14 are learning to build, then learning to
measure.

**Pairing.** Wednesday's post is the rebuild. This one does not get to borrow
its ending — it has to sit in the failure, or the pair does not work.

**Numbers:** none. The rebuild post carries the measurements; this one carries
the admission. Nothing for the register to gate.

**Confidentiality:** no employer, no client, no number. Nothing touches Asset 3.

---

## FINAL — ship this one

My first agent shipped with no evals.

Not light on tests. None. There wasn't a set of cases it had to pass, no score,
nothing that would've told me if a change made things worse, and I shipped it
anyway.

It demoed well, people used it, nobody complained loudly enough for me to
notice. Every one of those is a feeling rather than a measurement.

And I knew. I wasn't ignorant of evals, I just decided they could come later,
and later turned up about six months on with a backlog attached to it.

I still can't tell you what it got wrong. Not because I'm being coy about a
client, but because there's no record of how often it was right, or on what, or
whether the change I pushed one Tuesday quietly broke something that had been
working fine since March.

Without evals I was trusting whoever edited the prompt last. Including myself.

Writing the cases would have forced me to say what the thing was supposed to do,
which is the bit I kept postponing without admitting that's what I was
postponing.

Every change after that felt risky, so I touched it less and less, until I was
mostly just hoping it still did whatever it had been doing in the demo.

I rebuilt it six months later, this time with evals. I'll write about what
changed on Wednesday.

What did you ship without measuring, and is it still running?

#GTMEngineering #AIEngineering #AgentEvals #LLMOps #BuildInPublic

---

## Notes

**The wedge is the last-toucher line.** "Write evals" is advice anyone gives.
What makes it this account's is the reframe: an unmeasured agent is not
unmeasured, it is *defined by whoever last edited the prompt*. That turns a
testing chore into a question about who owns the behaviour, which is the same
move as the claim register and the creator/judge split.

**Why the confession is first and the rebuild is second.** Publishing the gap
is the Act's stated point. If this post hedged toward the fix it would become a
humblebrag, and the Wednesday post would have nothing left to land.

**Deliberately not spent here.** The actual eval design — must-pass cases,
calibration, judge separation — belongs to Wednesday. This post names none of
it.
