# Post 4 — the MUF database builder


**Marathon check:** icp · p50 · "Segment around observed economics, not arbitrary bands." The post is the size-band and fit half of that slide, built from public filings instead of a CRM — p44's "no customers yet" lane solved with public data rather than interviews. Extension, not contradiction.

**Figure check:** none · a step-by-step teardown carries its own structure.
Considered the needle in a haystack and rejected it: the find was not lucky,
it was a method, and the figure would misdescribe the work.

**Confidentiality:** Asset 3 is 🟠 amber (`kb/04-proof-inventory.md`). Method is
his, the client and the output data are not. No client name, no brand name, no
row of output. Aggregate counts only.

**Figure used:** none. The Augean stables went with the cut paragraph to Wed 14
(see *Cut, and where it went*). Plain is a legitimate outcome — `byline` §6 — and
nothing gets logged in the register's *In use so far* table for this post.

---

## FINAL — ship this one

Most of GTM engineering is not picking a sequencer.

It's parsing 22 franchise filings and proving that 40,533 of the 54,615 records were the same people counted twice.

Our entire ICP list was LLCs, and an LLC can't take a meeting. Every franchising brand has to file a Franchise Disclosure Document. It's public, and inside it is the full list of that brand's operators. That list was our ICP. Problem is it's all holding companies, not people.

Closing that gap is the actual job. Every state's Secretary of State runs a public registry of who registered that LLC. Entity name in, principal's name out. Free.

FDD → entity name → state registry → a human being → enrich → sequence.

20+ FDDs later that was 20,000+ ICP-tiered contacts, close to $300K in pipeline off cold outbound alone, and 10+ enterprise deals at $4.5K ACV. None of it started with a vendor list.

Everyone buys the same database and then wonders why all the replies look the same.

Now the honest part. On the stage I can measure cleanly, 5 states, 1,143 entities went in. 764 matched to a filed principal, and 475 of those gave me a name I'd actually put in a sequence. So 41% survived the whole way, for free. And "likely owner" still isn't owner, it's whoever registered the entity, usually them and sometimes their accountant. You tier on that, you don't trust it.

Any vertical with a filing requirement has the same door. Liquor licences, medical practices, contractors. The signal is already sitting in a government database and the enrichment is a name lookup.

What public filing is your ICP already sitting inside?

#GTMEngineering

---

## Carousel

**The slide plan lives in `content/post-04.yml`, not here.** It used to be
duplicated in this file and had already drifted to a different slide count. One
copy, and it is the one the renderer and the linter both read:

```
python render_diary.py            # renders the deck
python tools/contact_sheet.py out/post04
```

Twelve slides, rebuilt 2026-09-21 as a step-by-step teardown. Slide 1 is the
question plus the category claim, because the cover is what the feed shows and
65% never expand. Slide 12 closes on the hinge line.

The deck carries no figure from `kb/10-figurative-register.md` — the Augean
stables went to Wed 14 with the cut paragraph. Plain is a legitimate outcome
(`byline` §6), and nothing is logged in the register's *In use so far* table.

---

## gtm-post §7 review — 2026-09-18

| Check | Verdict |
|---|---|
| Named artefact behind it | ✅ `nova-abm-enrichment` run record, 5 states, measured |
| Archetype named, and only one | ⚠️ **see below** |
| Every number in the claim register; nothing 🔴 | ✅ linter-verified, all 🟠 |
| Own numbers carry their caveat in the post | ✅ "likely owner is not the same as owner"; "close to $300K"; "in pipeline" never "revenue" |
| Subject word in line one, line one under ten words | ✅ 9 words, "GTM engineering" present — the subject word is now the category itself |
| No burnt hook formula | ✅ a claim paired with a receipt in line two, which is what keeps it off the saturated-take shelf |
| Publishability gate | ✅ Asset 3 amber, client stripped — no client, brand, employer or output row |
| 0–3 hashtags restating the subject in the copy | ⚠️ `#GTMEngineering`, but "GTM" and "engineering" appear nowhere in the copy |
| No link in the body | ✅ |
| **One-line test** | ✅ **passes.** The 40,533 collapsed records and the 41% end-to-end rate and the "likely owner ≠ owner" distinction both require having measured. Someone without measurement discipline could not write these two sentences |

**Archetype — the real finding.** The calendar labels this **T (teardown,
archetype 2)**. After the 2026-09-17 reframe it is archetype **5, the proprietary
signal** — `kb/03-content-system.md` §1 lists *"FDDs. State SOS registries."* as
that archetype's own example. The label in `08-content-calendar.md` is now wrong
and has been corrected.

That leaves one paragraph out of archetype: *"3 of those 5 states publish the
entire registry as a file you can just download…"* plus the Heracles line. That is
an **implementation teardown** — how to get the data — inside a post about **what
the data is and what it produced**. The skill's rule: a draft that is two
archetypes at once gets cut in half and both halves are better.

It was the best-written passage in the post, which is exactly why it got tested
rather than protected. **Cut applied 2026-09-18** — see below.

**Length conflict, unresolved and his call.** `gtm-post` §5 says 800–1,600
characters for text. `kb/08` says 1,300–2,000 characters aiming at 1,500, and
**150–300 characters for a carousel caption**. This draft is 1,475 characters and
the calendar specs a carousel; post 3 shipped at 1,651 characters as full text
with a carousel alongside. Three live specs disagree; one should win.

---

## Cut, and where it went

Removed from FINAL on 2026-09-18:

> The thing I didn't see coming: 3 of those 5 states publish the entire registry
> as a file you can just download. I'd already written scrapers for 2 of them
> before I found that out. Heracles didn't shovel out the stables, he rerouted
> two rivers through them.

Not deleted — **deferred to Wed 14**, which `kb/08` already plans as *"When the
state hands you the bulk file, take the file."* Its numbers are registered
(138/154 scraped against 626/887 bulk) and the Augean stables becomes its opener,
where one figure carries a whole post instead of three sentences.

**This resolves the archetype violation at its root.** Week 5 plans four posts
off this asset — Mon 12 the signal, Tue 13 the conversion, Wed 14 the bulk-file
finding, Thu 15 fuzzy matching. The draft had collapsed the first three into one.

**Note the conflict:** the ordinal running order lists post 4 as "the MUF
database builder", one post; the Week 5 plan spends four slots on it. The week
plan is the more specific and is what this follows. One of the two should be
reconciled.

---

## Notes

**Reframed 2026-09-17** from a teardown of one pipeline stage into a
signal-engineering post. His note: show the expertise in *finding signal and
enriching people for outreach*, and land the outcome.

**Why the first draft read thin, and what actually fixed it.** It was scoped to
the SOS owner-resolution stage — 1,143 entities across five states — which is one
component of a system that produced 20,000+ contacts and close to $300K in
pipeline. The numbers were never the problem; the frame was. The outcome now
leads and the stage numbers became the evidence under it. Nothing was inflated,
and nothing needed to be.

**The order does the work.** Signal (a filing nobody reads) → gap (entities, not
humans) → mechanism (public registry, free) → scale (20+ FDDs, 20,000+ contacts)
→ outcome ($300K pipeline, 10+ deals) → rigour (41%, and what "likely owner"
actually means) → transfer (any vertical with a filing requirement). A reader who
stops anywhere still has the point.

**The caveat is load-bearing, and it must be the honest one.** The draft quoted
67% (the entity-match rate) and dropped 475, which is cherry-picking: 41% is what
actually reaches a sequence. Caught 2026-09-18; `kb/08` had already said "the
honest 41% persuades". The register now pins 41% as the number to quote. Defining "likely owner" in the post is what makes the $300K
credible rather than decorative.

**Double-count risk — resolved 2026-09-17.** The claim register also carries
*$255K intent-qualified pipeline via GEO*. He confirmed the two are **different
motions** — outbound here, GEO/intent there — so both are citable. They must never
be summed into one headline figure without saying which is which.

**Cut for length:** the scrape-vs-bulk split (138/154 against 626/887). It is
registered and it is a good detail, but it is a mechanism point in a post that is
now about outcome, and the Augean stables line already carries the finding. It is
the opener for a later teardown.

**What is not in here.** No client, no brand, no employer, no output rows. The
five states are not named — naming them narrows a method that transfers.

**Numbers registered 2026-09-17** in `internal/claim-register.md` at 🟠, the house
rating for his own measured work. The $300K is his statement, not a measurement
seen in the repo. Confirm both before this ships.
