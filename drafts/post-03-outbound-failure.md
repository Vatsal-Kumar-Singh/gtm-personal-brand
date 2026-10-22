# Post 3 — the outbound campaign that returned nothing


**Marathon check:** motion · p75 · "Three answers that signal channel noise" — the deck lists "outbound isn't working for us" there as no clear test, rather than a verdict. This post is the opposite case and says so: the campaign WAS a clear test, run to completion, and it still failed. A stated difference, not a silent one.

**Figure check:** none · the post is a measured failure with its own numbers.
A figure would soften a result that should land flat.

**1,462 characters. Hook 8 words, 57 characters. Zero em dashes.**

---

> 2,000 cold emails. Near-zero replies. Nothing was broken.
>
> Early on I ran an outbound campaign that looked correct at every step. Apollo
> for sourcing, Clay for personalisation, Smartlead for sending. Five or six
> ICPs, each one reasoned through. Every email properly personalised, not a merge
> tag with a company name dropped into it.
>
> It returned almost nothing.
>
> The tempting conclusion is that cold email is dead. It isn't. The real problem
> was that I'd built the whole thing on assumptions and left myself no way to
> find out which one was wrong.
>
> Six ICPs, and not one of them validated before I scaled to all six. A list I'd
> never checked for correctness. Deliverability I assumed was fine because the
> tooling told me it was. An offer I hadn't tested separately from the targeting.
>
> So when it failed, it failed as one lump. I can't tell you whether it was the
> list, the ICPs, the copy, the domain or the timing. I still can't, because
> nothing in that pipeline was instrumented to answer the question.
>
> That's the part I actually took from it. Personalisation doesn't rescue a list
> nobody has verified. And a channel you can't diagnose is a channel you can only
> run again and hope.
>
> What I'd do differently is boring. Validate one ICP before building six. Check
> the list is correct before sending to it. Measure at each stage instead of at
> the end.
>
> Has anyone here actually isolated why a cold campaign failed, instead of just
> rebuilding it and trying again?

Hashtag: `#GTMEngineering`, or none. No link. No availability line.

---

## The decision that makes this post work

**It does not end with a diagnosis.** Every failure post on LinkedIn closes with
a clean cause and a neat fix, which is how you can tell most of them are
reconstructions. This one says *I still don't know which of the five things it
was, because I hadn't instrumented anything that could tell me.*

That is both true and the strongest available version. It is also the only
honest ending given your own rule: you do not assert a cause you did not measure.
Naming the culprit here would contradict the wedge in the post that establishes it.

It sets up post 6 (annotation parsing, lossless by construction) as the answer:
the same person, later, measuring at each stage.

## Callbacks

Post 1 said: *"I've almost never seen anyone check the second one. I didn't
either, for a while."* This is that sentence's evidence, which is why it belongs
at 3 and not at 9.

## Publishability

| | |
|---|---|
| **No employer named** | The failure belongs to the campaign. Naming a past employer next to a poor result tells a future one how you will talk about them |
| Tools named | Apollo, Clay, Smartlead — a common stack, identifies nobody, and carries keyword weight |
| Numbers | 2,000+ emails and 5–6 ICPs are 🟠 in `internal/claim-register.md`, cleared for publication without attribution |
| Clay | Mentioned neutrally. Post 2 already noted the price rise; do not pile on |

## Pre-ship check

- [ ] Named artefact behind it — a real campaign, real volumes
- [ ] One archetype only — failure
- [ ] Every number in the claim register
- [ ] No employer named anywhere, including the comments
- [ ] Subject word in line one; line one under 10 words
- [ ] No burnt hook formula
- [ ] No link in the body
- [ ] Could a GTM engineer with no measurement discipline have written this?
      No — they would have ended it with a cause

## After posting

Stay 45 minutes. The predictable comments are *"it was deliverability"* and
*"your ICPs were too broad."* Both are guesses, and the reply that lands is the
same either way: **that is exactly the problem, I couldn't have proven either.**
Do not accept a diagnosis in the comments that you could not measure at the time.
