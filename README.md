# gtm-personal-brand

The strategy, evidence and tooling behind Vatsal's personal LinkedIn presence as
a GTM engineer. Objective, in priority order: a full-time GTM engineering role,
selective contract work, and eventually an agency.

This is **not** the client content engine. `linkedin-content-engine` sells a
product; this repo builds one person's credibility, and the rules differ — most
importantly, here the caveat next to a number is the content, not a liability.

## Read in this order

| File | What it settles |
|---|---|
| `kb/00-positioning.md` | **The wedge.** Read first. Everything inherits from it |
| `kb/01-linkedin-mechanics-2026.md` | Algorithm, format benchmarks, and where the sources contradict each other |
| `kb/02-profile-seo.md` | Headline, About, keywords — the one-afternoon job to do first |
| `kb/03-content-system.md` | Seven post archetypes, hooks, the weekly operating loop |
| `kb/04-proof-inventory.md` | **50 posts already queued** across nine assets |
| `kb/05-tool-stack-free.md` | The $0 stack, and which "free" tools are not |
| `kb/06-engagement-map.md` | Who to comment on, and how |
| `kb/07-conversion.md` | Job → contract → agency, and what a post must do to convert |
| `kb/08-content-calendar.md` | **The running order** — 79-post bank, 4/week, cadence and the length spec |
| `kb/09-authority-vs-dwell.md` | When a post optimises for topic authority and when for dwell |
| `kb/10-figurative-register.md` | **156 idioms, fables, named effects and corrected tales**, indexed by what you are trying to say |

`internal/` never gets quoted into a post:

- `internal/claim-register.md` — every number rated ✅🟡🟠🔵🔴 before it may be published
- `internal/open-questions.md` — what this KB could not settle, including the iVedha boundary

## Skills

Loaded automatically when working in this directory.

- **`gtm-post`** — draft or review a post. Refuses drafts with no artefact behind them.
- **`proof-to-content`** — turn a project, a run or a debugging session into queue entries.
- **`byline`** — write a supporting line. Searches for a figure before settling for prose.
- **`profile-audit`** — headline / About / keyword pass against real posting data.

## The gate

`tools/lint_draft.py` enforces the rules that used to be advice. It runs as a
`PreToolUse` hook on every write to `drafts/` and `out/` and denies the write.

```bash
python tools/lint_draft.py drafts/your-post.md
```

It blocks: a tale asserted in its popular (wrong) form, a contested effect stated
as fact, banned filler, dead or wrong-register slang, more than one slang term,
slang in a headline, a figure re-cut inside the 12-week window, and any number
not in `internal/claim-register.md`.

`tools/rules.yml` holds the patterns. `--selfcheck` fails if it and
`kb/10-figurative-register.md` disagree, so a figure cannot enter the register
without a rule to enforce it. That check runs before every lint.

## The wedge, in one line

> Connecting tools is getting easier. Understanding the mechanism underneath is
> the real work — and the test is whether success reproduces across verticals.

The niche is saturated with Clay screenshots and arrows. Almost nobody publishes
the second half — *and here is the evidence it is correct*. That gap is the
position, and it is defensible because it is already true of the work.

## Working this from another machine

```bash
git clone https://github.com/Vatsal-Kumar-Singh/gtm-personal-brand.git
cd gtm-personal-brand
python -m venv .venv && .venv/Scripts/activate      # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium               # easy to forget, breaks every render
python tools/verify_gates.py                        # expect 41/41
```

`verify_gates` passing is the proof the clone is complete. It renders real
slides, so it exercises Chromium, the font and every gate in one go.

**Nothing here depends on this machine.** No absolute paths in any code, the
Wimpy Kid font is vendored at `assets/fonts/` and base64-embedded into each
render rather than read from the system, and the GTM Marathon deck ships with
`sources/integrity.json` so `marathon_gate` can verify the extraction it seals.
The only absolute paths in the repo are cross-references to sibling projects in
`CLAUDE.md` and `kb/05`, and those are notes, not imports.

Two things that will bite on a second machine:

- **Open the session with the repo as the working directory.** The skills in
  `.claude/skills/` and the agents in `.claude/agents/` stay silently dormant
  otherwise, and `cd` mid-session does not fix it.
- **Never run `verify_gates` twice at once.** It rewrites `content/post-07.yml`
  and restores a snapshot; two runs corrupt the spec. It takes a lock now, so
  the second run refuses rather than racing.

## Start here

1. Paste the headline and About from `drafts/profile-about.md` — one afternoon,
   compounds under everything else.
2. Fill Featured with the Goodera repo, the LLM Council repo, and (later) the
   first carousel that lands. **Not the MOM PDFs** — `internal/open-questions.md` §0.
3. Claim the clean LinkedIn vanity URL. Thirty seconds.
4. Build the tracker sheet (`kb/05-tool-stack-free.md` §6).
5. Start the daily commenting habit (`kb/06-engagement-map.md`) — it works
   before the posts do.
6. **Mon 14 Sep: post #1 of the calendar.** *"A GTM engineer's job is not
   automating things."*

Then the loop in `kb/08-content-calendar.md`: 2 posts/week for a fortnight,
3/week after, 45 minutes present after each, 20 minutes of comments a day.
About 4.5 hrs/week.

## Ground rules

1. **Never publish a number that is not in the claim register.** 🔴 never ships;
   🟡 is attributed, not asserted.
2. **Own numbers ship with their caveat in the same post.** That is the
   credibility mechanism.
3. **Client material is method-only.** Nothing iVedha- or ForceNEX-specific
   leaves this repo. See `internal/open-questions.md` §1 — that boundary is not
   fully settled.
4. **Measure your own account.** By week eight the tracker outranks every
   benchmark quoted in `kb/01`, because those are 16,645 business pages and this
   is one personal profile.
