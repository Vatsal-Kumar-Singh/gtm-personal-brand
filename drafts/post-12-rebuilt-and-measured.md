# Post 12 — six months later I rebuilt it and measured everything

**Marathon check:** icp · p57 · "The goal is to build a system that gets better at finding it"

p57 closes the ICP section with two lines: an ICP is not a description of who
buys, it is a decision about who you say no to; and the goal is not a forever
ICP but a system that improves at finding one. This post is that slide with the
numbers attached — a classifier whose entire job is saying no to 610 of 644,
and whose value is that the next version can be measured against this one.

**Figure check:** none · a measured-result post. The numbers are the content,
and `kb/10`'s one-per-piece rule means a borrowed figure would take the single
memorable slot that 0.267 needs. Considered and dropped: Twyman's law (any
figure too good to be true) — it inverts here, because the number being
published is the embarrassing one.

**Archetype 1, the measured result** — `kb/03-content-system.md` §1, and the
highest-trust archetype in the system. Calendar **Week 3, Wed 30**. Proof
inventory row 56, the back half of the before/after pair. **Act II**, forest
green.

## Format — deliberately NOT the calendar's spec

The calendar says Carousel 10. **Six slides, matching post 11.**
`internal/post-performance.md` carries a pre-registered test: the next post
holds everything constant except topic and hashtags, so that out-of-network
share means something. Changing slide count would muddy the one measurement
that is actually set up to be read. Documents also carry +39% reach (🟡,
AuthoredUp), so a deck is right; ten slides versus six is the part that has to
wait.

**And the framing is deliberate.** The calendar files this under AI/agents.
Post 11 was framed that way and took 20% out-of-network, the worst of nine. The
same work is an **ICP classifier** — lead scoring, qualification, saying no —
which is squarely GTM engineering and is the cluster this account is supposed
to own. Same project, correct shelf.

**Numbers:** six, all ✅ in `internal/claim-register.md`, every one shipping
with its caveat in the same post. The headline is deliberately the worst one.

**Confidentiality:** the work is his own (Goodera take-home, public repo). No
employer, no client, no colleague.

---

## FINAL — ship this one

Six months after shipping that agent with no evals, I rebuilt it and measured
everything.

The job was scoring 644 LinkedIn engagers against an ICP definition and working
out which ones were worth a conversation. 34 came out the other end, which
means the system's real job was saying no 610 times.

Precision on the IN class came out at 0.971, recall 0.943, overall accuracy
0.986. Those numbers are real, and they're softer than they look, because I
labelled that 644-row holdout myself and a single annotator grading his own
classifier is the known weakness of the entire exercise.

The number I'd actually point at is the calibration error, which came out at
0.267 and is genuinely bad. When the thing said it was eighty percent sure, it
wasn't, and I could have left that line out of the writeup and literally nobody
would have asked me for it.

76 tests. 25 of 25 evals passing, 7 of 7 on the must-pass cases. About 99% of
rows resolve deterministically and only the last 1% ever reach an LLM judge,
which is why the run cost nothing in model spend and about six dollars in
Apify credits.

I don't think any of that is the point.

The point is that I can say any of it. Six months earlier the same kind of
system was running and the only honest thing I could tell you was that nobody
had complained yet.

An ICP was never a description of who buys from you, it's a decision about who
you say no to, and I've come round to thinking that a decision you can't
measure is just a preference you've automated.

Same rule whether it's a persona or a model, really. I don't trust a judgement
nobody checked, and that includes the ones I make.

What's the last scoring model you shipped, and do you know how wrong it is?

#GTMEngineering

---

## Notes

**The headline number is the bad one, on purpose.** 0.986 accuracy is the
flattering line and it leads nowhere; 0.267 calibration is the one that proves
the measurement happened. `gtm-post` §3: own numbers ship with their caveat in
the same post, and that is the credibility mechanism rather than a liability.

**The wedge is the last line of the argument** — a decision you cannot measure
is a preference you have automated. That turns ICP scoring from a modelling
task into a governance question, which is the same move as the claim register.

**Pairs with post 11 and does not repeat it.** Post 11 is the confession and
names no numbers at all. This one names six and never re-litigates the
admission. The link between them is one sentence.

**This is the clean test.** First post published with #GTMEngineering alone
from the start, on-cluster, format held constant against post 11. Out-of-network
absolute is the number to read — post 11 managed 69, and the pre-registered
threshold is ~150.
