# gtm-personal-brand — working instructions

Read `README.md` for what this is. This file is how to work on it.

**Start with the skills.** `.claude/skills/` carries the method — writing a post,
converting work into content, auditing the profile. They are more useful than
reading the KB end to end.

---

## Rules

Rules 1 and 6 are **enforced, not recommended**. `tools/lint_draft.py` runs as a
`PreToolUse` hook on every write to `drafts/` and `out/` (`.claude/settings.json`)
and denies the write. Run it by hand with:

```
python tools/lint_draft.py drafts/your-post.md
```

**1. No number reaches a draft without passing `internal/claim-register.md`.**
Not there, register it or cut it. 🔴 never ships. 🟡 is attributed, never
asserted. *Enforced.* A number on a line discussing the draft's own length is
demoted to a warning rather than dropped, so nothing disappears silently. The
escape hatch, when a number genuinely is not a claim, is a
`lint:allow-number <value>` comment in the file.

**2. His own numbers ship with their caveat in the same post.** 0.971 precision
travels with *"on a holdout I labeled myself"*. 0.986 accuracy travels with the
0.267 calibration error. Stripping the caveat to make the post punchier converts
it into the genre this whole account is positioned against.

**3. `internal/` never goes outward.** Same wall as the client engine, same
reason: the register is where it is recorded that a claim is weak, and that
record is exactly what must not appear in a post.

**4. Client material is method-only, and iVedha/ForceNEX specifics are red.**
The gate is per-asset in `kb/04-proof-inventory.md`. When uncertain it is amber.
`ivedha-kb/internal/decisions-log.md` outranks this entire repo.

**5. Plain English.** If a sentence would sound odd said aloud to a colleague,
it is wrong.

**6. A tale's popular version does not ship.** Newton's apple, Franklin's kite,
Edison and the bulb, the Picasso quote, Kodak, Xerox PARC, Blockbuster, New Coke
— the version everyone repeats is wrong in each case, and the corrected version
is the better line. Hedge it (*"the story goes"*) or correct it. Where the record
is genuinely contested — Hawthorne, Zeigarnik — say so. *Enforced.* The same gate
covers the banned filler list, the slang rules, and the 12-week re-cut window.
`kb/10-figurative-register.md` Part IV is the evidence; `tools/rules.yml` is the
enforcement.

---

## Changing a rule

`tools/rules.yml` is the machine-readable half of the register, and
`lint_draft.py --selfcheck` fails if the two disagree — so **a figure cannot be
added to Part IV without a rule to enforce it**, and a rule cannot name a figure
the register does not carry. That check runs before every lint, so the pair
cannot drift.

Which means: add a myth to the register and the next lint fails until you write
its rule. That is deliberate. If a term genuinely cannot be matched without
constant false positives, declare it under `skip:` with a reason rather than
leaving silence.

---

## Things that will bite you

**A fluent draft with no evidence passes every other check.** It will be
on-topic, correctly formatted, well-hooked, and indistinguishable from the
saturated genre. `gtm-post` §1 refuses these on purpose — do not route around it
because the slot is due.

**The benchmark data is business pages, not personal profiles.** Socialinsider's
1.3M posts come from 16,645 *business pages*. The whole strategy here is a
personal profile. Every format number in `kb/01` carries that caveat and most
blogs quoting it drop the caveat. Do not drop it.

**Sources in this niche contradict each other and all sound confident.**
Documents vs text for reach is unresolved; so is whether text converts better
for consultants. `kb/01` §5 records the conflicts rather than resolving them.
Adding a confident resolution because one blog asserted it is a regression.

**Vendor statistics dominate this topic.** Almost every number about LinkedIn is
published by someone selling a LinkedIn tool. Two widely-repeated ones are
outright unsourced ("AI posts get 45% fewer interactions", "links penalised
60%") and are marked 🔴. They will keep resurfacing in search results.

**The wedge is unproven, and that is recorded.** The "correctness" pillar is
genuinely differentiated, which also means nobody has demonstrated it has an
audience. `internal/open-questions.md` §6 lists it as an assumption. If it is
flat after six weeks, re-cut toward teardowns or signal engineering — both are
also true of him.

**Canon lives in exactly one place.** Do not copy a KB section nearer to where
you are working. Whoever opens the nearer copy reads the stale one, and nothing
tells them.

---

## The tools

Twelve of these existed before any of them was written down here, and one
consequence was that `marathon_gate.py` sat unreferenced for seven posts while
the weaker check it was built to replace stayed in force. A tool nobody can
find is a tool nobody runs, so this is the inventory.

**Two run on their own.** `lint_draft.py` is a `PreToolUse` and `PostToolUse`
hook on every write to `drafts/` and `out/`; it calls `marathon_gate.py` for the
Marathon check. Nothing else fires unless you fire it.

| Run it | When |
|---|---|
| `python tools/verify_gates.py` | **After touching any gate.** Breaks each one on purpose and fails if it does not notice. A green lint is equally consistent with gates that never fire — this is the difference. |
| `python tools/lint_draft.py drafts/x.md` | By hand, same rules the hook enforces. `--selfcheck` alone checks the register against `rules.yml`. |
| `python tools/marathon_gate.py` | Every draft plus the coverage sweep — `content/post-NN*.yml` and `out/post-NN*` must each trace to a draft that passes. The hook checks one file; only this checks the whole shipping surface. `--reseal` after replacing the deck. |
| `python tools/gauntlet.py` | Grades the words: render → measure → judge → revision packet. |
| `python tools/design_gauntlet.py content/post-NN.yml` | Grades the **picture**, same loop. `lint_draft` gates the words and `gauntlet` grades them; without this, every design defect waits for a human to open a PNG. Three shipped that way — a detached underline on eleven slides, damage dots inside the zones marked never-hit, and a layout script that had thrown `SyntaxError` at parse time and never run at all. `--rank` to compare variants, `--audit` to sweep. |
| `python tools/design_gates.py` | The measurable half of the above: overflow, collision, ink outside its box, margins, WCAG contrast, type size at feed scale, orphans. A rule belongs here whenever it *can* — asking a model whether two boxes overlap pays for judgement and gets worse arithmetic. |
| `python tools/doodle_gates.py` | Is the doodle catalogue usable at feed size — clipped, blank, or a blob. |
| `python tools/contact_sheet.py` | Tiles a rendered deck into one image for review. |
| `python tools/cover_variants.py` | Renders one cover several ways and tiles them to compare. |
| `python tools/series_shelf.py` | The six Act jackets side by side. |
| `python tools/refit_viewboxes.py` | Grows any viewBox clipping its own drawing, by measurement. |
| `python tools/geo_recall_harness.py` | What regex-on-output actually recovers from a model's text. |

`tools/rules.yml` is data, not a tool — the machine-readable half of the
register, tied to it by `--selfcheck`.

**The renderers in the root are the source of what shipped**, which is the only
reason to keep a script nothing imports: delete one and its PNG can never be
regenerated or corrected. `render_carousel.py` built `out/gtm-engineer-roles.pdf`
and its five slides, `render_post3_draft3.py` built `out/post03/draft3`,
`render_diary.py` and `render_doodle_sheet.py` are called from the doodle work,
and `fetch_logos.py` filled `assets/logos/`. Each carries its slide copy inline,
so the script *is* the source. When a post supersedes its own earlier layout,
delete the superseded renderer rather than leaving both — two scripts for one
post is how you edit the one that did not ship.

---

## Related repos

- `D:\Ivehda code\linkedin-content-engine` — the renderer and the product
  pipeline. Creatives for this account come from there
  (`kb/05-tool-stack-free.md` §2). It needs a personal brand config first —
  `internal/open-questions.md` §3.
- `D:\Ivehda code\ivedha-kb` — employer. Its rulings outrank this repo. Nothing
  from it is publishable here.
- `D:\PBX Code\goodera-icp-classifier` — public, and the strongest proof asset.
  Source of eight queued posts.
