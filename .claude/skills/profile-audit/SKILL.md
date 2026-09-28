---
name: profile-audit
description: Audit or rewrite the LinkedIn profile for GTM-engineer search visibility — headline, About, Featured, Skills, Experience bullets. Use when setting the profile up, after a positioning change, before a job search push, or when posts are getting reach but not producing profile views or DMs.
---

# Auditing the profile

Content earns the click; the profile converts it. When posts get reach and
nothing happens, this is usually where the leak is — and it is a one-afternoon
fix that compounds under every post afterwards.

Reference: `kb/02-profile-seo.md`. This is the procedure over it.

## 1. Headline — do this first, it is most of the value

Indexed at roughly 5× other fields, and the first ~45 characters are what appear
in search results, Google, notifications and **every comment byline**. At 15
comments a day the headline is the highest-impression asset on the account.

Check, in order:

- [ ] `GTM Engineer` inside the first 45 characters, exactly that string
- [ ] At least two of `Clay` / `Python` / `n8n` present
- [ ] No "aspiring", "enthusiast", "passionate", "helping X do Y", or pipe soup
- [ ] Reads as a claim defensible in an interview tomorrow

The word to fight over is **aspiring**. It removes him from every recruiter
search for the role while adding nothing a hiring manager wanted to know. The
work is shipped; the title describes the work, not the tenure. Three drafted
variants are in `kb/02-profile-seo.md` §2.

## 2. Keyword coverage

Score the profile against the keyword table in `kb/02-profile-seo.md` §3 —
sourced from 3,342 real postings, so it is what recruiters actually filter on.

Report as a gap list: keyword, % of postings naming it, where it currently
appears, where it should. Prioritise by the percentage.

**Apply the honesty gate.** Only claim a tool he could be interviewed on
tomorrow. If Clay coverage is thin, do not paper over it in the profile — flag
it as the gap it is. `internal/open-questions.md` §2 has the recommended fix: a
weekend of work that also produces a post nobody else can write.

## 3. About section

- [ ] First two lines work as a hook — only ~2 lines show before "see more"
- [ ] First person, no third-person biography voice
- [ ] Three specific outcomes, each with a number
- [ ] The *how he works* paragraph present: deterministic-first, measured,
      cost-capped. This is the differentiator and it belongs in prose
- [ ] A scannable stack line carrying the keyword block
- [ ] One explicit line on what he wants
- [ ] Email in plain text
- [ ] No paragraph over three lines on mobile; no "passionate about"

## 4. Featured — most commonly empty, highest-converting

This is where a hiring manager decides. Three items, no more:

1. The Goodera repo or README — the strongest single artefact
2. One document carousel
3. One teardown post

If Featured is empty, lead the audit with that finding, ahead of anything in
Experience.

## 5. Everything else, ranked by payoff

- **Skills** — order matters; Clay, Python, n8n, data enrichment, RevOps in the
  top three shown. Endorsements are noise; the keyword indexing is not.
- **Experience bullets** — every bullet gets a number and a tool name. "Built X
  that did Y, measured at Z." Rewrite any bullet without a number.
- **Banner** — six words stating the wedge. Render it with the engine.
- **Custom URL**, **Open to work** (recruiters-only), **profile photo**.

## 6. Report format

Findings ordered by expected impact, not by page order. For each: what is there
now, what it should be, and why — citing the specific KB section. End with the
three changes worth doing today if nothing else gets done.

Do not rewrite the whole profile unasked. Propose the headline and About in
full, since those are hard to specify in the abstract; leave the rest as
instructions applicable in ten minutes.
