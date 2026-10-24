# Content queue


**Marathon check:** none · a scheduling queue, not a draft. Each post it lists carries its own check.

**Figure check:** none · a scheduling queue, not a draft.

The 25-post backlog from shipped work lives in `kb/04-proof-inventory.md`. This
file is for **new** material as it occurs.

Format:

```
| date | source | one-sentence post | archetype | format | the number | the caveat | gate |
```

Fill *the number* and *the caveat* at queue time, not at draft time. If you
cannot fill them now you will not manage it on Sunday either, and the entry
quietly becomes an evidence-free post.

Archetypes: measured result · teardown · contrarian mechanism · failure ·
proprietary signal · cost · market read (`kb/03-content-system.md` §1)
Gates: 🟢 publish · 🟠 method only · 🔴 do not post (`kb/04-proof-inventory.md`)

---

| date | source | post | archetype | format | number | caveat | gate |
|---|---|---|---|---|---|---|---|
| 2026-10-24 | Vatsal, reading post 12 | **The same rule at three altitudes: a single annotator grading his own labels, an agent grading its own homework, and a pipeline that refuses to let the maker judge.** The through-line he spotted between post 12's caveat and proof-inventory rows 39/47/48/50 | contrarian mechanism | doc carousel | none asserted — the artefact IS the evidence | the creator/judge split is this repo's own, so it is his to publish; the LLM Council instance is open source | 🟢 |

---

## Shipped

Move rows here after publishing, and add the result. This is what the monthly
review reads.

| date | post | format | impressions 24h | saves | comments | DMs | note |
|---|---|---|---|---|---|---|---|
| | | | | | | | |


---

## Queued thinking — the self-judging thread (added 2026-10-24)

Vatsal spotted that post 12's caveat — *"a single annotator grading his own
classifier is the known weakness of the entire exercise"* — is the same
principle as proof-inventory row 39, *never let an agent grade its own
homework*. He is right, and the link is better than either post alone.

**The plan already carries four versions of this** and none of them connect:

- row 39 — never let an agent grade its own homework (text)
- row 47 — five model families, cross-judging, never same-family (LLM Council)
- row 48 — an earned confidence score: a model's self-confidence must never
  become the system's confidence
- row 50 — when the judges disagreed, the system used to quietly fake consensus

`kb/08` §recycling explicitly says this mechanism can run three times a year
and land differently each time. It is one of the few genuinely reusable ones.

**The strongest version is the one nobody has written down, and it is in this
repo.** The post is one rule at three altitudes:

1. **Human.** A single annotator grading his own labels. Post 12's caveat.
2. **Model.** An agent grading its own output. Row 39, the LLM Council.
3. **System.** A pipeline that *structurally cannot* let the maker judge —
   `tools/design_gauntlet.py` refuses a verdict where `creator_agent` equals
   `judge_agent`. Not a convention, a block.

The third one has receipts, which is what makes it this account's post rather
than a generic AI-safety take. The separate judge in that pipeline caught
things the maker could not see about its own work: a drawing whose red rings
made it argue the inverse of its slide, a false claim in the maker's own
report, and reasoning that reached the right verdict for the wrong reason. All
logged in `out/verdict-passA-round*.json`.

**Do not ship it next.** Post 12 already uses the single-annotator line as a
caveat, and running the thesis immediately after would spend the callback. Let
it sit at least three posts, then open on the human case — which is the one a
marketing audience has lived — and climb.

**Marathon check when it is drafted:** ai gtm · p122 · "AI does the work.
Humans own the judgment." Same page post 11 used, which is fine three posts
apart and is genuinely the slide this argues.
