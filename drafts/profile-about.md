# Profile copy — drafts


**Marathon check:** positioning · p24 · "what it helps them achieve, and why they should choose it over alternatives" — the deck's three questions. They apply to a person's About section as much as to a product: what would they do without you, and why choose you over that. (First attempt paraphrased this slide and the gate refused it, which is the gate working.)

**Figure check:** none · an About section states position plainly. A figure in
a profile reads as a slogan.

---

## Headline — recommended

```
GTM Engineer | Clay · n8n · Python — outbound pipelines you can measure | $45K ARR, 2.3% reply
```

First 45 characters: `GTM Engineer | Clay · n8n · Python — outboun` — the
searched string and two high-frequency tool keywords land above the truncation.

**Alternative, proof-first** (stronger for peers, slightly weaker on keywords):

```
GTM Engineer | Closed $45K ARR at 2.3% reply, then measured why | Clay · n8n · Python · GEO
```

**Alternative, GEO-forward** (use if the GEO/AEO pillar outperforms in weeks 4–8):

```
GTM Engineer | Clay · n8n · Python | ABM, outbound & GEO — pipelines you can measure
```

Do not hedge the title. You hold the role at a YC-backed B2B SaaS company —
"aspiring", "learning", "exploring" all remove you from the recruiter search for
`GTM Engineer` and buy nothing.

---

## About — draft

> Most ICP lists are wrong and nobody has measured how wrong.
>
> I build the GTM data layer — enrichment, scoring, signal pipelines, outbound
> infrastructure — and then I measure it, which turns out to be the rare half.
>
> Some of what that has looked like:
>
> • Six months at a YC-backed HR-tech SaaS: ran ABM for a franchising
> conference and closed 10+ enterprise deals at $4.5K ACV off a 2.3% response
> rate across email, LinkedIn, cold call and in-app. About $45K ARR, and a US
> franchise/QSR foothold that did not exist before.
>
> • Built the pipeline behind it: 20+ Franchise Disclosure Documents scraped and
> parsed, franchisee entities cross-verified against Secretary of State filings,
> then Apollo and Clay enrichment — 20,000+ ICP-tiered, outreach-ready contacts
> from public data competitors were not touching.
>
> • $255K in intent-qualified pipeline from GEO-driven demand generation, $50K
> of it converted. Separately, 95%+ deliverability across 500+ contacts, because
> SPF, DKIM and DMARC were configured rather than assumed.
>
> • An ICP classifier that took 644 LinkedIn engagers down to 34 in-ICP
> prospects. I hand-labeled all 644 as a holdout to check it: 0.971 precision,
> 0.943 recall. Calibration is still poor (ECE 0.267) — the ranking is
> trustworthy, the confidence scores are not yet.
>
> How I work: rules before models — deterministic gates resolve about 99% of
> rows and the model only sees the ambiguous 1%, where it is allowed to answer
> "I don't know" instead of guessing. A labeled holdout before a claim. A hard
> cost ceiling on every run. And the failure published next to the result.
>
> Over-reliance on AI is the fastest way to stop being useful at this job. The
> work is judging what to automate, when, and where a human has to stay in the
> loop.
>
> Stack: Clay · Apollo · Instantly · Dripify · HubSpot · n8n · Python · SQL ·
> Playwright · RB2B · LangChain · SEO/GEO/AEO · data enrichment · lead scoring
>
> Open to GTM engineering roles and a small number of contract projects.
>
> vatsalarjun14@gmail.com

Roughly 1,900 characters — comfortably inside the 2,600 limit, and the first two
lines work as a hook before the "see more" cut.

**Availability — decided 2026-09-10, it stays in.** The closing line above is
deliberately contract-framed rather than job-framed; keep it that way. Both
employers can read this profile, and *"open to a small number of contract
projects"* is a practitioner with a side practice, while *"open to new
opportunities"* is one thing only.

Also switch on LinkedIn's **recruiters-only "Open to work"**. It is invisible to
your network, it is free, and recruiters search rather than browse — so it does
the job the public line cannot, at no exposure. Full risk table:
`internal/open-questions.md` §1a.

**One thing to check before pasting:** personal email, not the work one. Already
correct above.

**Experience order** (resolved — `internal/open-questions.md` §5):

```
Virya.ai — GTM Engineer · B2B product          current
iVedha   — GTM Engineer · B2B SaaS             current
Peoplebox.ai (YC'22) — GTM Engineer      01/2026 – 06/2026
Savaria The Doodhwaala — Marketing Director   10/2024 – 11/2025
PocketFM · Radisys (Jio) · NIIT (Coforge)     internships
```

Close the Peoplebox end date at June on both the CV and LinkedIn — it currently
reads "Present", which cannot be true alongside two live roles and is the kind of
detail a careful hiring manager notices.

**Do not soften the six months.** Everything in that stint landed inside two
quarters, during a final semester. Dated, it is a compression story; open-ended,
it is unremarkable.

---

## Banner — six words

- `GTM automation you can measure.`
- `Rules first. Models on the remainder.`
- `Your ICP list is wrong. I measure how wrong.`

Render at 1584 × 396 with the engine once the personal brand config exists.

---

## Featured — three items, in this order

1. **`goodera-icp-classifier`** — the README is the strongest single artefact you own
2. **`aonxi-llm-council`** — five model families cross-judging; the line *"the
   hard part isn't wiring up API calls, it's not lying"* does more work than a
   paragraph of positioning
3. The first document carousel that lands (likely Week 3's FDD pipeline)

Swap item 3 for the first failure post once one performs. **Do not feature the
MOM PDFs** — `internal/open-questions.md` §0.

---

## Experience bullets — rewrite rule

Every bullet gets a number and a tool name. The résumé bullets are already in
this shape; port them across rather than rewriting from memory, and cut each to
one line on mobile.

The four that carry the most weight, in order: the $45K ARR / 2.3% response
line, the FDD → 20,000+ contacts pipeline, the $255K GEO pipeline, and the
95%+ deliverability line.
