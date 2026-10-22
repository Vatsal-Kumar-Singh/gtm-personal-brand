# Post 9 — TOFU/MOFU/BOFU is buying intent, not topic

**Marathon check:** motion · p87 · "Buyer journey: one CBO, six stages" — the
deck builds a six-stage journey for **one persona** and separates the stages by
*what they ask*, not by what the question is about. Awareness is "Why are
branches flat?"; Category Selection is "Data vendor or dashboard?"; Product
Evaluation is "Works on ground? Syncs with field app?". Same buyer, same
subject, six different asks. That is the whole post: the stage lives in the ask.
p83's buyer-empathy grid is the same claim as a framework — its columns are WHAT
THEY ASK / THINK / DO, and not one of them is a topic.

**Figure check:** **The three little pigs** (kb/10 §25) — *"Straw is faster and
gets you to the same shape. The difference only appears under load."* Used, and
the fit is exact on the register's own wording: topic scoring is faster and
gets you to the same shape — a number, a bucket, an MQL that is indistinguishable
from a real intent score until you route somebody on it. The wind is the actual
buyer. Chosen by Vatsal over a named effect on 2026-10-06.

Considered and rejected: **the streetlight effect** (Nasreddin, §1) was written
and worked — it carries *why* the swap happened, which the pigs do not — but
§Rules says **one per piece**, and the pigs carry the more load-bearing half:
that the wrong thing and the right thing look identical before the test. The
streetlight's "because it is easy to measure" survives in plain prose instead.
**The ugly duckling** is misfiling against the wrong cohort, which is one thing
judged wrongly, not three things collapsed into one. **Procrustes** is forcing
reality to fit, which is the next post's problem.

Word collision checked: "shape" would otherwise mean *silhouette* in the figure
and *form of the signal* in the payoff. The figure now uses "from the road all
three are a house", so "shape, not subject" stays unambiguous.

Archetype **3, the contrarian mechanism** — `kb/03-content-system.md` §1.
Calendar **Week 2, Wed 23**. Proof inventory row 37. Format **carousel, 11
slides** (both sources agree). **Act I**, crimson — same book as posts 6, 7, 8.

**Artefact:** his own curriculum. `internal/open-questions.md` §0 lists
*"TOFU/MOFU/BOFU as buying intent rather than topic, and that models
keyword-match it wrong"* among the original teaching.

---

## THE CLAIM PROBLEM — read before shipping

`kb/04` row 37 and `kb/08` Week 2 both title this post **"and every model I
tested gets it wrong."** That is a measured claim and **there is no test.** The
only source in the repo is one line of teaching notes saying models
"keyword-match it wrong", which is an assertion, not a measurement.

The register already rules on this exact shape, in its GEO-Consultant row:
*"These numbers were never measured… Never state it as a measured result. Say
'lossless by construction', not '100%'."* Same discipline applies here.

**So the title claim is cut**, and the post runs on the argument that does not
need a test: a topic classifier cannot separate buying intent **by
construction**, because the same topic sits at every stage. That is stronger
than a benchmark anyway — a benchmark is beaten by a better model next quarter,
and a structural argument is not.

**If a measured version is wanted**, two honest routes, neither taken yet:
1. Score a keyword/topic classifier against a labelled set. Needs no model API,
   measures the real claim, and could ship as a number.
2. Test actual models. Constrained: external API keys are not used on this
   account; the `claude` CLI on the Max plan is. So it would be "the models I
   could test", never "every model".

**Numbers:** none. The post asserts no measurement, which is the point of the
rewrite. Nothing new to register.

---

## FINAL — ship this one

Three houses, and from the road all three are a house. Straw, sticks, brick.
Only the wind tells them apart.

Most of the intent scoring I've built or inherited was the straw one.

It isn't scoring intent at all, it's scoring subject matter, and those aren't
the same thing. "Why is our pipeline data such a mess", "CRM migration
checklist" and "migration cost for 40 seats" are one topic and three completely
different buyers, and a classifier that works off the topic files all three of
them in the same bucket without blinking.

Nobody does that thinking topic is intent. They do it because topic is
countable and intent is a judgement, and one of those fits in a dashboard by
Friday.

What I've found holds up is behaviour. Comparison language, seat counts, a named
competitor, somebody coming back a second time to the pricing page after three
weeks of nothing. I stopped caring what the page was about and started caring
what the reader was doing on it.

Open your last twenty high-intent leads. How many were actually high intent,
and how many were just on topic?

#GTMEngineering #B2BMarketing #DemandGen #LeadScoring #RevOps

---

## Notes

**The wedge is the swap.** "Intent is not topic" on its own is an observation.
What makes it this account's is naming *why* the swap happened — topic is
measurable and intent is a judgement — and then giving the shape-not-subject
signal list, which is a build instruction rather than an opinion.

**The claim cut is the credibility move, not a loss.** The honest version is
also the more durable one: a model benchmark expires, a structural argument does
not. Saying so plainly in the post was considered and rejected as inside
baseball — it belongs in this file, not on a slide.

**Deliberately not spent here.** "Case-study views are the strongest buying
signal you are not scoring" is proof-inventory row 43 and its own post. It is
named here as one signal in a list and not developed.

**Confidentiality:** no employer, no client, no number. Nothing here touches
Asset 3. The CRM-migration example is generic and invented for the post.
