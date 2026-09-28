---
name: proof-to-content
description: Turn a shipped project, a debugging session or a run into a series of LinkedIn posts for the personal GTM brand. Use when new work lands, when the content queue is running low, when a project finishes, or when something broke and the lesson is worth publishing. Produces queue entries with archetype, format, the number and the caveat already attached.
---

# Converting work into content

The account's advantage is that the work already exists. This skill is the
conversion step, and it runs *after work happens*, not on a Sunday when the
queue is empty and the specifics have been forgotten.

## 1. Do this while it is fresh

The single biggest loss in this system is reconstructing a debugging session a
week later. What made it a post — the exact error, the wrong hypothesis held for
two hours, the number before and after — is gone by then, and what remains is a
generic lesson anyone could have written.

Append to `drafts/queue.md` the same day. One line is enough:

```
2026-09-09 · Frontline · full C: drive killed the headless run, no error raised · failure · text
```

## 2. Interrogate the artefact

Five questions, in order. Most projects yield 3–8 posts; if you are getting one,
you have not asked all five.

**What was measured?** Not what was built — what number came out, and against
what baseline. No number → go to the next question, do not invent one.

**What broke?** The most valuable output of any project. Include the wrong
hypothesis, not just the fix. A post saying "X was broken, I fixed it" is worth
a tenth of one saying "I was certain it was Y for two hours, here is why that
was reasonable and wrong."

**What did it cost?** Per run, per row, per month. The GTM feed is nearly silent
on unit economics and every buyer cares.

**What was the non-obvious fork?** Every pipeline has one decision that could
credibly have gone the other way. That decision is the post; everything else is
context for it.

**What is still wrong?** Unmeasured, lucky, or known-bad. This is the caveat,
and it is mandatory — see `kb/00-positioning.md`.

## 3. Split until each post is one idea

The Goodera classifier is eight posts in `kb/04-proof-inventory.md`, not one,
because it contains eight separable ideas. The test: can you state the post in a
single sentence with no "and"? If not, split it.

Splitting is not padding. A post carrying three ideas gets read as none of them.

## 4. Set the publishability gate first

Green / amber / red, per `kb/04-proof-inventory.md`. Do this **before** drafting,
not after — an amber asset drafted as if green has to be rewritten, and the
rewrite always reads defensive.

- 🟢 Own work, public repo, own numbers → publish freely
- 🟠 Client work → publish the *method and the public-data insight only*. No
  client, no company name, no output rows, no volumes that identify the account.
  The mechanism is nearly always the interesting half.
- 🔴 iVedha/ForceNEX internal, leadership rulings, unpublished positioning →
  nothing. If it would be awkward in a review, it is red.

When uncertain, it is amber. See `internal/open-questions.md` §1 — the boundary
is not fully settled and this skill has no authority to settle it.

## 5. Write the queue entry

One row per post, appended to `drafts/queue.md`:

```
| # | one-sentence post | archetype | format | the number | the caveat | gate |
```

Fill **the number** and **the caveat** columns at queue time, not at draft time.
If you cannot fill them now, you will not be able to on Sunday either, and the
entry will quietly become an evidence-free post — the exact failure that
`gtm-post` §8 exists to prevent.

## 6. Sequencing

Do not publish one project's posts back to back. Interleave across pillars so
the Topic Authority fingerprint stays broad within the niche and the feed does
not read as one long advertisement for a single repo. Roughly: one post from an
asset, then two from elsewhere.

Lead a series with its **failure** post, not its result post. The failure earns
the attention that the result post then spends.
