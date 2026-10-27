# Post performance — measured, not remembered

**Internal.** Nine posts, in publication order, supplied 2026-10-23. This
replaces the earlier four-post version, which used draft numbering and was
confounded by post age. Everything below is the live account.

## The table

| # | Opening | Impr | out-net % | OUT | Reached | Eng | React | Comm | Save | Send | PV | Foll |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | GTM Engineer responsibilities, India | **2,098** | **68%** | **1,427** | 1,212 | 36 | 18 | 4 | **13** | **1** | 16 | 2 |
| 2 | Five months of sequences | 967 | 49% | 474 | 484 | 21 | 16 | 3 | 2 | 0 | 11 | 2 |
| 3 | 22 franchise filings | 771 | 40% | 308 | 340 | 30 | 18 | **8** | 4 | 0 | 10 | 0 |
| 4 | Your biggest competitor is doing nothing | 500 | 25% | 125 | 201 | 21 | 17 | 3 | 1 | 0 | 7 | 0 |
| 5 | Lead gen vs demand creation | 641 | 48% | 308 | 341 | 24 | 18 | 3 | 3 | 0 | 3 | 0 |
| 6 | MQLs vs SQLs | 547 | 30% | 164 | 272 | 20 | 16 | 2 | 2 | 0 | 1 | 0 |
| 7 | Three houses | 496 | 35% | 174 | 241 | 16 | 12 | 2 | 2 | 0 | 1 | 1 |
| 8 | Three blind men | 420 | 21% | 88 | 192 | 12 | 7 | 4 | 1 | 0 | 4 | 0 |
| 9 | My first agent shipped with no evals | 343 | 20% | 69 | 156 | 7 | 6 | 0 | 1 | 0 | 1 | 0 |

## Correlations, nine points

| Pair | r |
|---|---|
| **impressions vs saves** | **+0.960** |
| **impressions vs out-of-network %** | **+0.892** |
| impressions vs post order | **−0.777** |
| impressions vs engagement rate | −0.522 |
| impressions vs comments | +0.299 |

## What the numbers actually say

**1. Saves predict reach better than anything else measured, by a long way.**
r = +0.960 is not a hint. Reactions do not predict it, comments barely do
(+0.299), and engagement rate runs *backwards*. If one number is worth
optimising on this account, it is saves.

**2. The decline is the out-of-network tap closing.** Out-of-network share went
68 → 49 → 40 → 25 → 48 → 30 → 35 → 21 → 20. The algorithm has progressively
stopped showing him to strangers, and that — not engagement quality — is what
the impression decline is made of. In-network reach is roughly flat across the
run; only the stranger traffic collapsed.

**3. Post 1 is not an outlier, it is the whole dataset.**

- Post 1 out-of-network: **1,427**. Posts 2–9 combined: **1,710**.
- Post 1 saves: **13**. Posts 2–9 combined: **16**.
- Post 1 is the only post in nine with a **send**.

One post did roughly as much stranger-reach as the following eight together.

**4. Nothing has ever been reposted.** Zero, across all nine. One send, on post
1. These are the two signals that put a post in front of an audience the
account does not have, and eight consecutive posts have produced none.

**5. Follower conversion has collapsed, not just reach.** Five followers from 54
profile views overall — and **four of the five came from posts 1 and 2.** Seven
posts since have produced one follower between them.

## The live hypothesis — REPLACED 2026-10-23

The earlier "reference value" theory is withdrawn. Vatsal was not convinced, and
researching the platform produced a hypothesis that fits the data better and has
an actual mechanism behind it.

### What the 2026 algorithm research says

Sources: Melanie Goodman's synthesis of Richard van der Blom's *LinkedIn
Algorithm Report 2026* (1.3m posts). All 🟡 — vendor/consultant research,
attributed, never asserted. Registered in `claim-register.md`.

- LinkedIn moved from a **Relationship Graph to an Interest Graph**. Only ~31%
  of the average feed is first-degree; ~25% is second/third; ~10% is Suggested
  Posts from strangers. Follower count and reach are structurally decoupled.
- Distribution is driven by **Topic Authority** — an internal credibility score
  built from *topic consistency*, *engagement quality* and *semantic clarity*.
  "If it cannot categorise you into clear topic clusters, your content travels
  poorly."
- **Creators who scatter content across unrelated topics confuse this system.**
- Posts **without** hashtags outperform hashtagged ones by 5–10%. Default 0–3.
  **Generic hashtags actively confuse classification and attract the wrong
  audience.** 10+ carries a 30–50% penalty.
- Platform reach has **permanently reset to a lower baseline**. 2024 levels are
  gone, while average engagement is up ~18%.

### The hypothesis

**Out-of-network share is the readout of Topic Authority, and the topic
fingerprint has been getting progressively more scattered.**

Under an Interest Graph, stranger-reach is precisely what a clear topic
classification buys. In-network reach is roughly flat across all nine posts;
only out-of-network collapsed, 68% → 20%. That is the shape of a classifier
losing confidence, not of an audience getting bored.

The topic sequence across nine posts:

| # | Topic cluster | out-net |
|---|---|---|
| 1 | **what a GTM engineer does** (role definition, India) | **68%** |
| 2 | outbound sequencing failure | 49% |
| 3 | data parsing / public filings | 40% |
| 4 | sales psychology (status quo) | 25% |
| 5 | demand gen vs lead gen | 48% |
| 6 | MQL vs SQL / sales ops | 30% |
| 7 | intent scoring | 35% |
| 8 | marketing org mindsets | 21% |
| 9 | **AI agent evals** — not GTM at all | **20%** |

Post 1 is not the best post because it was saveable. It is the best post
because it is the single most **topic-defining** thing on the account: it told
the classifier exactly which cluster this person belongs to. Post 9 is the
furthest from that cluster and has the worst stranger-reach in the run.

This subsumes the save correlation rather than competing with it — a reader
saves a definition of their own job, and the algorithm reads both the save and
the vocabulary as the same signal.

### My own intervention, which the research says was harmful

Every shipped post up to #6 carried **exactly one hashtag: #GTMEngineering.** A
clean, consistent, single-cluster signal.

On posts 7, 8 and 9 I added four to five generic cross-cluster tags —
#DemandGen, #LeadScoring, #RevOps, #ProductMarketing, #AIEngineering, #LLMOps,
#BuildInPublic — on a hypothesis I had already flagged as weakly evidenced.
Those three posts carry out-of-network shares of 35%, 21% and 20%, the two
lowest in the run.

**This is confounded with recency** and cannot be separated with nine points:
they are also the three most recent posts, and reach declines with order
regardless. But the mechanism is now documented, the intervention was mine, and
reverting it costs nothing.

**Action: go back to #GTMEngineering alone.** If a second tag is ever used it
must sit inside the same cluster, never a generic one.

### The comment signal is worse than neutral

Vatsal, 2026-10-23: the comments come from **the same two or three people**,
plus occasional freshers asking for advice. Nobody senior in GTM, nobody
credible in the discipline.

Topic Authority takes *engagement quality* as an input. An account whose
engagement comes from a small fixed cluster of early-career accounts is being
told, repeatedly, which audience it belongs to. That is consistent with the
comment correlation being near-zero (+0.299) while saves correlate at +0.960:
saves come from strangers who found the content useful, comments come from the
same handful of people regardless of what was posted.

### On the grace-period theory

Plausible, and I could not substantiate it. The 2026 research describes a
**platform-wide** permanent reset in reach and says nothing about a per-account
honeymoon that decays over a first handful of posts. It does say daily posting
costs 26% average reach per post and that 2–4 a week is the sweet spot.

So: not disproved, but unsupported by the best source found, and it does not
explain why *out-of-network specifically* collapsed while in-network held. The
Topic Authority mechanism does.

### The test

Post one unmistakably on-cluster GTM-engineering post, with **#GTMEngineering
alone**, using the role vocabulary heavily in the body copy rather than in
tags. If out-of-network share recovers above ~40%, Topic Authority is the
mechanism. If it stays near 20%, the decline is account-age or the platform
reset and the topic theory is dead.

## Why the decline, and what working accounts actually do — 2026-10-24

Researched because Vatsal asked plainly and the hypotheses so far were mechanism
without an answer. All figures 🟡 and attributed; sources in `claim-register.md`.

### The thing I had missed: distribution is decided in the first hour

- **87% of posts die in the first hour.** The 13% that survive generate
  meaningful engagement in the first ~5 minutes (van der Blom, 1.7m posts).
- **Comments in the first 5 minutes boost reach ~4.2×.**
- **An author replying within 30 minutes gets 64% more comments and 2.3× more
  views** (Closely HQ, 2025).
- **A save drives ~5× the reach of a like and ~2× a comment** (AuthoredUp, 3m
  posts). Independent confirmation that saves matter — even though *this
  account's* save data was too thin to prove it.

This reframes everything. Reach is not awarded for quality over days; it is
awarded or withheld in the first hour based on engagement velocity. Nine posts
with 2–4 comments, from the same two or three people, almost certainly arriving
hours later, fail that test every single time. The ceiling is being set before
anyone reads the post.

Post 1 is consistent with this: a new poster is a novelty, it drew 16 profile
views, and whatever early burst it got cleared the velocity bar once. Nothing
since has.

### The environment is actually in his favour, which hurts the grace-period theory

LinkedIn's **March 2026 feed rebuild** moved to a single LLM-powered ranking
model that scores posts by percentile, and it **gave a reach lift to members
with fewer connections**. Small accounts have a structural edge now, not a
penalty. Around **1–2% of members post weekly**, so the stage is near-empty.

That makes "the honeymoon ended" a weaker explanation than it looked. The
platform is not throttling him for being small. It is declining to distribute
posts that fail the early-engagement test.

### What accounts that actually grow do — the consistent pattern

Across every credible source, the same four things, and only one of them is
posting:

1. **They comment daily, on other people's posts.** Justin Welsh (700K): "I
   comment 100% every day." The mechanism is explicit — *your next client meets
   you in someone else's comment section first.* Every comment carries your
   headline into a room you are not in. A thoughtful early comment on a large
   account can generate **50–200 profile visits**. The advice is to build a list
   of 20–30 creators whose audience is your buyers, and comment early on them.
2. **Their profile converts.** 60% of profile visitors check Featured, and an
   optimised profile converts **40–60% of visitors into followers.** This
   account converts **9%** — 5 followers from 54 views. That is the single
   worst number in the entire dataset and it is a one-time fix.
3. **They reply to their own comments inside 30 minutes.** 64% more comments,
   2.3× views. Free, and tied directly to the first-hour mechanism.
4. **They post 3–5 times a week, on one topic.** Not more. Daily costs ~26%
   average reach per post.

### What this means for the content work

Documents and carousels get **+39% reach and +30% engagement** (AuthoredUp, 3m
posts), so the deck pipeline is not wasted. But no amount of craft in a caption
changes a first-hour verdict reached before anyone has read it.

**The content is not the bottleneck. The first hour is, and the profile is.**

## TEST RESULT — post 12, read 2026-10-27

**651 impressions · 27% in-network · 73% out-of-network · 411 reached**
7 engagements (5 reactions, 0 comments, 2 saves, 0 sends) · 5 profile views · 0 followers

### Against the thresholds written before the post existed

| | pre-registered | actual |
|---|---|---|
| out-of-network share | above ~40% = topic is the lever | **73%** |
| out-of-network absolute | under ~150 = did not travel | **475** |

Both cleared, not marginally. **73% is the highest out-of-network share in the
entire run**, above post 1's 68%, and 475 absolute is second only to post 1's
1,427.

Against the post immediately before it — same project, same author, framed as
AI engineering instead of GTM:

| | post 11 | post 12 |
|---|---|---|
| impressions | 343 | 651 |
| out-of-network | 20% | **73%** |
| out-of-network absolute | 69 | **475** |

**Stranger reach went up 6.9×.**

### What this falsifies

**The decline theory is dead, not merely unsupported.** Post order was the
strongest and most stable correlation in the data at r = −0.899, and it
predicted roughly 300 impressions at ~20% out-of-network. The post returned
651 at 73%. A theory that predicts a continued fall does not survive a 6.9×
rise in the thing it was explaining. Vatsal's grace-period hypothesis and my
own account-age reading both go with it.

**Topic Authority is the surviving explanation.** The classifier responded to
an on-cluster post the way the Interest Graph model says it should: in-network
barely moved while out-of-network multiplied.

### CORRECTION, same day — this was not a one-variable test

Vatsal disclosed after the result was written that two further things changed,
and the earlier version of this section named only one confound. It was wrong
to call Topic Authority "the surviving explanation". **Four things changed at
once:**

1. **Topic.** Reframed from AI engineering onto the GTM cluster.
2. **Hashtags.** Shipped with #GTMEngineering alone instead of five generic
   cross-cluster tags.
3. **The profile.** New headline, banner, photo, and Services added.
4. **A ten-day gap** between post 11 and post 12.

That is not a test. It is four simultaneous interventions and one outcome.

**Why the profile change may matter more than the post.** The headline is a
direct input to topic classification — it is what the system reads about *who
you are*, and it travels into every comment you leave, not just this post. The
2026 research carries a case of a consultant changing only headline and About
and seeing reach climb 226% and engagement 327% (🟡, vendor-sourced). On the
evidence available, **the profile edit is at least as plausible a cause as the
post's framing**, and possibly more so, because it affects everything at once
rather than one post.

Note these are not independent hypotheses: headline and topic framing are the
*same mechanism* — both are topic signals to the classifier. Topic Authority
could still be the explanation while the post itself contributed little.

**The ten-day gap cuts both ways.** Below the 2–4/week the research calls
optimal, and the same research warns that going quiet and returning without
re-anchoring gets you deprioritised. He did re-anchor, with a new headline and
an on-cluster post, so gap-then-re-anchor is a live fourth candidate and
cannot be separated from the other three.

### What survives the correction

**The decline theory is still dead.** That conclusion does not depend on
knowing which intervention worked. Post order was the strongest correlation in
the data at r = −0.899 and predicted roughly 300 impressions at ~20%
out-of-network; the post returned 651 at 73%. A theory predicting continued
decline does not survive a 6.9× rise in the thing it explains, whatever caused
the rise.

**What does NOT survive: any claim about which lever did it.** One outcome
cannot resolve four interventions. The practical position is that all four are
cheap, all four point the same way, and none should be reverted to find out.

### How to actually learn from the next one

Post 13 is the second on-cluster post, with the same hashtag, the same new
profile, and a normal gap. If it also lands above 40% out-of-network, that
rules out the one-off and narrows the field — the profile and topic signals
persist while the novelty of the change does not.

**Change nothing else on post 13.** Not the profile, not the cadence, not the
format. The value of the next data point is entirely in it being boring.

### The new problem, visible for the first time

Reach is no longer the bottleneck. Conversion is.

- **475 strangers reached. 0 followers.**
- 5 profile views from 475 out-of-network impressions — a 1.05% click rate.
- 0 comments, 0 reposts, 0 sends.

The engagement rate of 1.08% is the lowest in the run, which is expected given
ER runs inversely to reach and is not the story. The story is that the account
finally reached a new audience at scale and converted none of it. Every
previous post could blame distribution. This one cannot.

**That moves the profile fix from "worth doing" to the single highest-value
action available**, and it is a one-afternoon job that compounds under every
post after it.

## Post 12 — early read, superseded

Shipped with #GTMEngineering alone, on-cluster, six slides, format held against
post 11. The pre-registered test.

**36 hours in: 600+ impressions, 7 engagements.**

Post 11 took 343 impressions in total. This is already ~1.75x that, inside two
days, which is the first time the run has gone up rather than down.

**The test cannot be read yet.** The threshold was written on out-of-network
share and out-of-network ABSOLUTE, and neither is in hand. 600 impressions at
20% out-of-network is 120 strangers; at 45% it is 270, and those point at
opposite conclusions. **Ask for the in/out split before concluding anything.**

Engagement rate is 1.17%, the lowest in the run — which is expected rather than
alarming, since ER runs inversely to reach across all nine prior posts. Do not
read it as the post being weak.

Nothing here is confirmed until the split arrives and the post stops
accumulating. Recorded now so the number is not reconstructed from memory later.

## PRE-REGISTERED TEST — written 2026-10-23, before post 10 exists

Rule 6 of this file says write the hypothesis down before the numbers arrive.
This is that, and it is the only way the next result can honestly be wrong.

### What changed
Vatsal stripped the extra hashtags from every live post on 2026-10-23. All nine
now carry **#GTMEngineering alone**, which is what posts 1–6 shipped with before
I scattered them.

### Confound, stated up front
Posts 7, 8 and 9 were edited *after* they had accumulated most of their
impressions. Their final numbers are a blend of pre-edit and post-edit
distribution, so **they cannot be used as evidence either way.** Any movement
in those three is uninterpretable. Do not read it as a result.

### The actual test: the next post
Published clean from the start. Conditions:

- **One hashtag: #GTMEngineering.** Nothing else.
- **On-cluster**: GTM engineering, the thing the account is for. Not AI
  engineering, not general marketing, not sales psychology.
- **Role vocabulary in the body copy**, not in tags. The classifier reads the
  copy; that is where the topic signal has to live.
- Normal cadence. Do not also change posting time, format, or length — one
  variable at a time or this is worthless.

### What each outcome means, decided now

| Out-of-network share | Reading |
|---|---|
| **above ~40%** | Topic Authority is the mechanism. Topic discipline is the lever, and the content calendar should be re-cut around two or three clusters. |
| **25–40%** | Ambiguous. Needs a second clean post before anything is concluded. |
| **near 20%, as posts 8–9** | Topic theory is dead. The decline is account age or the platform-wide reset, and **no content variable is worth tuning** — the effort moves to distribution: commenting into other people's audiences, and the profile conversion fix. |

### What this test cannot settle
Topic scatter and post order remain confounded even here: the next post is also
the latest post. A single on-cluster post recovering reach is suggestive, not
proof. Two consecutive on-cluster posts holding above 40% would be.

### The number that matters more than reach
Out-of-network **absolute**, not share. Post 9 managed 69. Anything under ~150
means the post did not reach meaningfully beyond the existing audience,
whatever the percentage says.

## Sensitivity check — added 2026-10-23, and it costs me two claims

Vatsal: "saves might even be from the same set of people." Correct instinct, so
the correlations were re-run with post 1 dropped.

| | all nine | without post 1 | without 1–2 |
|---|---|---|---|
| saves | **+0.960** | **+0.608** | +0.940 |
| out-of-network % | +0.892 | **+0.864** | +0.824 |
| post order | −0.777 | **−0.899** | −0.868 |
| comments | +0.299 | +0.498 | +0.796 |

**The saves finding is not robust.** It collapses from 0.960 to 0.608 the
moment post 1 is removed, which means it was largely one data point wearing a
correlation coefficient. 13 saves cannot come from a three-person cluster, so
post 1's saves were genuinely broad — but every other post sits at 1–4 saves,
which is exactly the range a small fixed audience produces. Do not optimise on
saves on the strength of this.

**Post order is the strongest and most stable relationship in the data**, and
it gets *stronger* when post 1 is removed (−0.899). Nothing about content
explains reach as well as how late the post was published.

**And a correction: in-network reach is NOT flat.** The earlier entry asserted
that, and the absolute numbers say otherwise.

| | post 1 | post 9 | change |
|---|---|---|---|
| in-network | 671 | 274 | **−59%** |
| out-of-network | 1,427 | 69 | **−95%** |

Both fell. Out-of-network fell far harder. That still favours a distribution
story over an audience-boredom story, but "flat" was wrong and the Topic
Authority hypothesis rests on a weaker footing than it was given.

**What this means for the two live theories.** Topic scatter and post order are
perfectly confounded — the topics got more scattered *as* the posts got later.
Nine points cannot separate them, and the raw strength of the order correlation
is at least as consistent with Vatsal's grace-period theory as with mine. His
theory is back on the table on the strength of the data, even though I could
not source it.

## WITHDRAWN — the earlier hypothesis, kept for the record

### Reference value (replaced 2026-10-23)

Post 1 is the only post on this account with **reference value** rather than
**insight value**.

It lists the concrete responsibilities of a role, in numbered pillars, for a
named market. That is a thing a reader bookmarks because they will want it
again — when they write a JD, argue a scope, or prep an interview. Everything
since has been an argument: status quo, intent is not topic, three mindsets,
no evals. An argument is read once and agreed with. You do not save an
argument, and the save data says nobody has.

This is consistent with the save correlation and with the fact that post 1 also
carries the only send. It is a hypothesis, not a finding: n=1 for the format,
and post 1 also had whatever new-account boost LinkedIn gives.

**Predicted test:** one reference-shaped post — a checklist, a teardown
template, a numbered scope definition, something with a market named in it —
should outperform the surrounding arguments on saves, and the reach should
follow. If it does not, the reference-value theory is dead and the decline is
purely account-age.

## What is NOT supported

- **Format.** Carousels occupy both the top and bottom of the earlier
  four-post cut. Nothing in nine posts separates text from carousel.
- **Comments driving reach.** r = +0.299. An earlier version of this file
  called comments the only clean signal, on three data points. It was wrong.
- **Engagement rate as quality.** It runs inversely to reach (−0.522), which is
  mechanical: a wider audience is a less invested one. Only compare ER between
  posts of similar reach.

## Rules

1. Numbers go in here the day they settle, before any analysis is written.
2. Derived rates are computed here, not in a post. A rate that reaches a draft
   must exist in `claim-register.md` first.
3. His own numbers may be asserted **with the caveat that it is a small account
   and a nine-post sample** — which is the credibility move, not a weakness.
4. Percentages lie about small numbers. Convert a share to an absolute first:
   post 5 looks healthier than post 4 on out-of-network share until you see it
   is 308 against 125.
5. **Do not draw a line through two points.** Three conclusions in the earlier
   version of this file died that way.
6. Write the hypothesis down *before* the next post's numbers arrive. The
   reference-value test above is the live one.
