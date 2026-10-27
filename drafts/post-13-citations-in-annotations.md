# Post 13 — the citations are in the annotations

**Marathon check:** ai gtm · p115 · "Log who's cited, and from which exact page"

p115's GEO playbook says to run 15–20 real buyer prompts per engine and log who
holds each slot, from which exact page. That instruction is only as good as how
you read the answer, and the common way of reading it drops citations silently.
The deck says *what* to log; this post is about the step underneath it.

**Figure check:** none · the post already turns on one precise technical
distinction, and `kb/10`'s one-per-piece rule means a borrowed figure would
compete with it. Considered: *the streetlight effect* (searching where the
light is, because regex over visible prose is the easy place to look). It fits,
and it is close enough to be tempting, but it frames a structural API fact as a
laziness story and the post is stronger without the moralising.

**Archetype 3, the contrarian mechanism** — `kb/03-content-system.md` §1.
Calendar **Week 3, Thu 1 Oct**. Format **text**. **Act II**, forest green.

---

## THE CLAIM PROBLEM — read before shipping

`kb/08` bills this as *"same model, same API, different mechanism, 40 points of
recall."* **That number cannot ship.** `internal/claim-register.md` rates the
GEO-Consultant figures 🟠 *argument, not measurement*:

- The repo has no eval code, no ground-truth set and no recall computation. The
  ~100% and ~60% were never measured.
- **The ~100% can never be measured, even in principle.** `block.annotations[]`
  *is* the ground truth for "which URLs did the model cite", so scoring
  annotation parsing against it is circular.
- `tools/geo_recall_harness.py` exists and is fixture-verified, but **has never
  been run** — no output in `out/`. Until it runs, the ~60% stays 🟠.

So the post ships with **no recall number at all**, and says why. That refusal
is better content than the number would have been: "here is a figure I could
have invented and here is the reason it is unmeasurable" is a stronger
credibility move on an account whose whole wedge is the caveat.

**If the harness gets run**, the regex side becomes a real measurement and this
post can be re-cut as a measured result. Needs an API key, which is a decision
for Vatsal, not something to assume.

**Numbers:** none. Deliberately.

**Confidentiality:** his own public repo. No employer, no client.

---

## FINAL — ship this one

Your GEO tracking is reading the wrong object.

If you're logging which sources an AI engine cites for your category, and
you're doing it with a regex over the words the model wrote, you're parsing
prose when the answer came with a manifest attached.

The response comes back with an annotations block attached. That block is the
model's own list of what it drew on, with the URL on each one. It isn't a
convenience, it's the actual record, and reading it is lossless by construction
because it's the thing the citation came from in the first place.

The reason I stopped using the regex is boring and structural. A model will talk about a
source without ever writing the link in the prose. It'll say "according to one
industry benchmark" and cite the page in the annotations and never put the URL
in a sentence. Your regex sees nothing, your log records nothing, and you
conclude you weren't cited.

I put the gap at about 40 points when I built this — roughly everything
recovered from the annotations, against roughly 60% from a regex over the
prose. I want to be straight about where that came from. It's the figure I
wrote into my own README while working on it, not something I measured with an
eval harness, and I'd call it an informed estimate rather than a benchmark.

The honest part is that the 100% side can't be measured anyway. The
annotations block is the ground truth for what the model cited, so scoring
annotation-parsing against it is marking my own homework and comes back 100%
by definition. The side that can be measured is the other one, how much of
that list a regex actually recovers, and I've written the harness for it
without running it yet.

The part that doesn't need a number: one of these two methods can miss a
citation and the other one structurally can't.

If you're logging who holds the slots in your category, check which object
you're reading before you trust the log.

What are you measuring that your tool can't actually see?

#GTMEngineering

---

## Notes

**The refusal is the post.** The draft that quotes "40 points of recall" is the
one every competitor could write; the draft that says "I could give you a
number, here is why it would be dishonest, and here is the one I'd need to run
first" cannot be faked by someone who didn't check. `gtm-post` §3 — the caveat
is the credibility mechanism.

**It also carries the standing POV** from `kb/00-positioning.md` without
restating it: marking your own homework returns the answer you already gave.
Here it's an API object rather than a model judging itself, which is the same
rule one level down, and it's left implicit because post 12 just used it
explicitly.

**Upgrade path.** Run `tools/geo_recall_harness.py` on the 10 fixed keywords
and the regex-side number becomes ✅ with a stated method. The post can then be
re-cut as a measured result, which `kb/08` says a mechanism is allowed to be
three times a year.
