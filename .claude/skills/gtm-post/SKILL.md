---
name: gtm-post
description: Draft or review a LinkedIn post for Vatsal's personal GTM-engineer brand — pick the archetype, write the hook, attach the evidence and its caveat, set the format. Use when writing, reviewing or rescuing any post for the personal account, choosing between text and carousel, or checking whether a draft is on-wedge before it ships.
---

# Writing a post for the personal account

This is not the client engine. That one sells a product; this one builds one
person's credibility. The rules differ in one decisive way: **here, the caveat
is the content.**

Read `kb/00-positioning.md` before the first post of any session. Everything
below assumes it.

## 1. Refuse the request if there is no evidence

Before writing a word, name the artefact this post comes from — a run, a bug, a
cost, a measurement, a decision in a real pipeline. Pull it from
`kb/04-proof-inventory.md`.

**If there is no artefact, do not write the post.** A post with no evidence is
the saturated genre this account is positioned against, and shipping one costs
more than skipping a slot. Say so and offer an artefact-backed alternative
instead.

## 2. Pick the archetype before writing

Seven of them, in `kb/03-content-system.md` §1. The archetype fixes the
structure, and structure is most of the difficulty. Naming it also catches the
most common failure in seconds: a draft that is two archetypes at once is a
draft that will be cut in half and both halves will be better.

Highest-trust archetype, and the one to reach for when unsure: **the failure
post**. Something broke, here is the diagnosis. Competitors structurally cannot
write these, because they never measured and so never found out.

## 3. The evidence rule

Every number in the draft must appear in `internal/claim-register.md`.

- Not there → register it or cut it.
- Rated 🔴 → cut it. No exceptions, including "everyone says this."
- Rated 🟡 → attribute it ("Socialinsider's 2026 benchmarks put documents at
  7%"), never assert it.
- **His own numbers ship with their caveat in the same post.** 0.971 precision
  travels with *"on a holdout I labeled myself"*. 0.986 accuracy travels with
  the 0.267 calibration error. This is not hedging — it is the entire
  differentiator, and burying it converts the post into the thing it argues
  against.

## 0. Before anything else: the Marathon check

`kb/11-gtm-marathon.md` distils two sources sitting in `sources/` — the GTM
Marathon deck (123 slides, five named practitioners) and the organisers' own
companion file. **Read the section that matches the post before drafting a
word**, and record which one in the draft:

    **Marathon check:** messaging (deck p63). ...what it settled...

`tools/lint_draft.py` denies any write to `drafts/*.md` without that line, so
this is not a reminder. `none` is a legitimate answer for a post that touches
none of the five sections — positioning, ICP, messaging, motion, AI GTM — but it
has to be written down, so skipping is a visible decision rather than an
accident.

Why it is rule zero: post 7 was drafted as *"the same ad does both jobs, only the
reader changes."* That would have taught people to keep the creative and
re-target it. The correct mechanism — the messaging is the variable — was on
slide 63 of a deck already on disk. The error survived a full render and two
design treatments before a human caught it.

Where the account agrees with the material, say so and go one step further.
Where it disagrees, **disagree out loud** — an unflagged silent difference is
the drift this exists to stop. Every number in those sources is 🟡 at best; the
companion marks several *"as cited in-session, not independently verified"*.


## 4. Hook

First two lines are the post; 65% never expand. Line one under ten words, with
the subject word in it — Topic Authority reads the copy, not your hashtags.

The explicit formulas are burnt in 2026: "Unpopular opinion:", "Here's what
nobody tells you", "Let that sink in", any 🚨. Use the lever, not the
announcement of the lever. Openings that fit this account — a bare number with
its unit, a concession, a cost, a named mistake, a refusal — are listed with
examples in `kb/03-content-system.md` §2.

## 4a. Name the channel in the hook

Set by Vatsal 2026-10-27. **Every post states which channel it is about, inside
the first two lines**, where someone decides whether to expand.

The channels, taken from the live headline so profile and posts agree:

**SEO / AEO / GEO · LinkedIn · Outbound email · CRM and automation**

Do not write it as a label. `Channel: outbound email` reads as metadata and
wastes the most valuable line on the page. **Put the channel word inside the
hook**, which fixes two things at once:

- the reader knows in one line whether this is for them
- the classifier reads the channel vocabulary in the copy, which is where topic
  signal actually lives — not in the hashtag

```
✗ "Everyone parses the answer text for URLs."
      — true, sharp, and the reader has no idea what this is about

✓ "Your GEO tracking is reading the wrong object."
      — same claim, same length, channel named, and it is a better hook
        because it tells someone whose job this is that it is their problem
```

A hook that names the channel is almost always the stronger hook, because
"wrong object" is abstract until you know which object. If naming the channel
makes the line worse, the hook was leaning on mystery, and mystery does not
survive the 140 characters that show before "see more".

## 4b. Bylines go through the register first

**Before the draft ships, run the `human-voice` skill.** The captions were
flagged as high-AI on 2026-10-14 and `lint_draft.py` now blocks on it — the
biggest tell is not vocabulary, it is how many lines in the post could be
screenshotted on their own.

Any supporting line, kicker or slide caption: run `byline` before writing it. The
rule there is that a figure — an idiom, a fable, a named effect — beats a
restatement, and `kb/10-figurative-register.md` is indexed by what you are trying
to say. Plain is a legitimate outcome; restating the headline never is.

## 5. Structure

```
Hook (1–2 lines, subject word present)
The situation — concrete, 2–3 lines
The mechanism — what was done and why
The number — with its qualifier attached
The caveat or the failure — one line, non-negotiable
The ask — a question a peer would actually answer
```

One idea per line. Blank line between blocks. 800–1,600 characters for text.
No emoji bullets, no `✅` grids, no external link in the body — links are the
lowest-reach format on the platform.

## 6. Format

Default by archetype: teardowns and measured results → **document carousel**,
1080×1350 (4:5), 8–12 slides, rendered by the engine
(`kb/05-tool-stack-free.md` §2). Contrarian takes, failures and cost posts →
**text**. Anything with one chart → text + image.

For a carousel, the cover slide has to carry the argument alone — it is what
appears in the feed. Write the cover last, from the finished argument.

## 7. Before it ships

- [ ] Named artefact behind it — a run, a bug, a cost, a measurement
- [ ] Archetype named, and only one
- [ ] Every number in the claim register; nothing 🔴; 🟡 attributed
- [ ] His own numbers carry their caveat **in the post**
- [ ] Subject word in line one; line one under ten words
- [ ] No burnt hook formula
- [ ] Publishability gate checked — green, or amber with client stripped
      (`kb/04-proof-inventory.md`). Nothing iVedha/ForceNEX-specific.
- [ ] `**Marathon check:**` line naming the kb/11 section consulted
- [ ] 0–3 hashtags restating the subject already in the copy, or none
- [ ] No link in the body
- [ ] **The one-line test**: could a competent GTM engineer with no measurement
      discipline have written this exact post? If yes, it is off-wedge.

## 8. The failure this skill exists to prevent

The draft that is fluent, on-topic, correctly formatted, and contains no
evidence. It will pass every other check and read like every other post in the
niche. The claim register and step 1 are there to make that outcome structurally
harder, not to slow the writing down.
