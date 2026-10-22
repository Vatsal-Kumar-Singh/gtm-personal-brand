# Post performance — measured, not remembered

**Internal.** This file exists because on 2026-10-02 post 8 was converted from a
single card to a carousel on the strength of a remembered number. Four posts of
real data then arrived, and nearly every conclusion drawn along the way has had
to be retracted. The graveyard is kept below on purpose.

Record every post here the day the numbers settle. Rate nothing from memory,
and **check the format against `out/` before asserting it.**

## The four posts with numbers

| | **Post 3** theoretical ICP | **Post 4** FDD builder | **Post 6** status quo | **Post 7** same jar |
|---|---|---|---|---|
| Format | **carousel, 3 slides** | carousel, 12 slides | single card | carousel, 10 slides |
| Impressions | **891** | 659 | 416 | 229 → **350** |
| Members reached | 458 | 298 | 169 | 135 (at 229) |
| In-network | **48%** | 57% | 74% | 56% (at 229) |
| Out-of-network | **52%** | 43% | 26% | 44% (at 229) |
| Social engagements | 19 | **24** | 18 | 16 (at 229) |
| Reactions | 15 | 16 | 15 | 13 (at 229) |
| Comments | 3 | **6** | 3 | 1 → **2** |
| Reposts | 0 | 0 | 0 | 0 |
| Saves | 1 | 2 | 0 | 2 → **1** |
| Sends | 0 | 0 | 0 | 0 |
| Profile viewers | **11** | 8 | 7 | n/c |
| Followers gained | **2** | 0 | 0 | n/c |
| Hashtags | **5** | 1 | 1 | 1 |

Post 3's creative lives in `out/post03/draft3/` and has no spec in `content/`,
because it was rendered by `render_post3_draft3.py` — deleted in the ponytail
cut and recoverable from git. That absence is what made it look like a text
post. It is not.

## Derived

| | Post 3 | Post 4 | Post 6 | Post 7 |
|---|---|---|---|---|
| Engagement rate | **2.13%** | 3.64% | 4.33% | **6.99%** |
| Impressions per member | 1.95 | 2.21 | 2.46 | 1.70 |
| Out-of-network impressions | ≈ **463** | ≈ 283 | ≈ 108 | ≈ 101 |

## The confound that undercuts the whole table — read this before the rankings

On 2026-10-04 post 7 was re-read at **350 impressions, up from 229 — a 53% rise
in a few days.** Every row above is a snapshot taken at a different post age,
and the newest post was always the one freshest off the press.

Now put the table in publication order:

| Post | 3 | 4 | 6 | 7 |
|---|---|---|---|---|
| Impressions | 891 | 659 | 416 | 350 |

**That is a perfect monotonic decline with recency.** The "ranking" this file
has spent four revisions interpreting may be nothing but how long each post has
been live. Every hypothesis below that leans on the ordering — hashtags, tool
names, deck length, specificity — is confounded by age, and none of them can be
separated from it with the data here.

What survives the confound:
- The **zeros**: 0 reposts and 0 sends on every post, at every reading. Age
  cannot explain a zero.
- **2 followers against 26 profile viewers.**
- **Flat reactions** (15, 16, 15, 13) across a 2.5× reach range.

What does not survive: any claim that one post "beat" another. Compare posts at
the same age or do not compare them.

**Needed before the next analysis:** the ship date for each post. Without it
this file can describe posts but cannot rank them. Ask Vatsal.

Also note post 7's **saves went 2 → 1**. Engagement is not monotonic; people
un-save. A metric that can go down is a metric that needs a date stamp.

## The graveyard — every conclusion this file has had to retract

**Dead #1: "out-of-network is capped near 100."** From posts 6 and 7. Post 4
landed 283; post 3 landed 463.

**Dead #2: "the carousel under-reaches."** Carousels hold 891, 659 and 229.

**Dead #3: "comments order with impressions."** Held perfectly at n=3 (6, 3, 1
against 659, 416, 229) and was written up as the only clean signal here. Post 3
has 3 comments on 891 impressions.

**Dead #4: "the top post is the one that shows a build."** Post 4 was top at
n=3 on that reasoning; post 3 beat it by 35% with a failure narrative.

**Dead #5: "the best-reaching post has no creative at all."** Asserted from the
absence of a `content/post-03.yml` without ever looking in `out/`. Post 3 is a
**3-slide carousel**. Vatsal caught it. The lesson is the same one `kb/12`
already records: check the artefact, not the index.

**Still standing: engagement rate runs inversely to reach.** 2.13% / 3.64% /
4.33% / 6.99% against 891 / 659 / 416 / 229 — perfect inverse ordering, 4 of 4.
Mechanical: wider reach, less invested marginal viewer. **A high ER on a small
denominator is not a quality signal.** Compare ER only across similar reach.

**Still standing, and now stronger: format does not explain reach.** Three of
the four are carousels and they occupy 1st, 2nd and 4th place. The single card
sits in the middle. Slide count does not order either: 3, 12, 1, 10 against
891, 659, 416, 229.

## What post 3 has that the others do not

Hypotheses. n=4, one post each, no controls.

1. **Five hashtags against one.** #GTMEngineering, #AutomatedOutbound,
   #AIMarketing, #Clay, #ClaudeCode. The others carry #GTMEngineering alone.
   The register rates the no-hashtag advantage 🟡 and puts the penalty at 10+,
   so five is not penalised.
2. **It names tools in the body** — Apollo, Clay, Instantly, Dripify, Claude
   Code, Whisper, Avoma. Those are topic clusters with large existing audiences
   attached. The most plausible mechanism for 52% out-of-network, and free to
   test.
3. **It is the only post with a forward pointer** — "The next post is on the MUF
   database builder."
4. **It is the shortest deck: 3 slides.** The two long decks, 12 and 10, are
   2nd and 4th, so this orders no better than anything else — but the winner
   being a 3-slide deck is worth one deliberate test, because it is cheap.
5. **Specificity survives even though "build post" died.** Post 3 is a story
   carrying 2.3%, $4.5K ACV, 20,000+, 10+ deals and five months. The two posts
   with no figures at all, 6 and 7, are bottom.

## What is true across all four, and is the real problem

- **0 reposts and 0 sends. Every post.** The two signals that put a post in
  front of a genuinely new audience. Nothing has produced one.
- **2 followers in four posts** against 26 profile viewers. The only post that
  converted anyone is the one that reached furthest out-of-network.
- **Reactions are flat: 15, 16, 15, 13**, across a 4× reach range. They measure
  nothing useful here.

## Consequence for post 8

Format is not the lever; that now holds across four posts and is the one
conclusion that has survived every new data point. Post 8 ships as a carousel.

The changes this table supports are cheap and testable: **carry more than one
hashtag**, and **name the tools and named concepts in the body copy** where
honest. Post 8's caption already contains Dixon & McKenna and the JOLT Effect
and tags neither.

## Rules

1. Numbers go in here the day they settle, before any analysis is written.
2. Derived rates are computed here, not in a post. A rate that reaches a draft
   must exist in `claim-register.md` first.
3. His own numbers may be asserted **with the caveat that it is a small account
   and a four-post sample** — which is the credibility move, not a weakness.
4. Percentages lie about small numbers. Convert a share to an absolute first.
5. **Do not draw a line through two points.** Most of the graveyard came from
   exactly that.
6. Write the hypothesis down *before* the next post's numbers arrive, so it can
   be wrong honestly.
7. **Never infer a post's format from the repo.** `content/` only holds specs
   from post 4 onward. Look in `out/`, or ask.
