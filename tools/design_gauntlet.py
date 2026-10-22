"""The gauntlet for the picture. A fork of `gauntlet.py` for rendered slides.

    python tools/design_gauntlet.py content/post-06.yml
    python tools/design_gauntlet.py content/post-04.yml --judge-model ""
    python tools/design_gauntlet.py --rank design-post-06
    python tools/design_gauntlet.py --audit

Same loop, different artefact:

    render -> measure deterministically -> judge with vision -> revision packet

WHY THIS FORK EXISTS
--------------------
`lint_draft.py` gates the words and `gauntlet.py` grades them. Nothing looked at
the render, so every design defect had to be caught by a human opening a PNG.
Three got through that way and were only found when this file's gates were first
run: a detached underline that had shipped on eleven slides, damage dots drawn
inside the zones labelled as never hit, and a layout script that had thrown
SyntaxError at parse time and never run on any slide ever rendered.

The split between the two halves follows the content-gauntlet skill's first
rule — a rule goes in the gates whenever it CAN:

  tools/design_gates.py   anything measurable. Overflow, collision, ink painted
                          outside its own box, margins, baseline adherence,
                          WCAG contrast, type size at feed scale, ink density,
                          orphans, deck length. Never wrong about what it checked.

  the rubric below        anything that needs eyes. Does the drawing depict the
                          argument or just the noun; would a reader who saw only
                          the image take away the post's claim; does anything in
                          the drawing contradict the point it illustrates.

Nothing measurable is in the rubric. Asking a model whether two boxes overlap
pays for judgement and gets arithmetic, worse than the arithmetic.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import sys
from dataclasses import dataclass, asdict
from datetime import datetime

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import design_gates as D              # noqa: E402
import gauntlet as G                  # noqa: E402
import lint_draft as L                # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


@dataclass(frozen=True)
class Criterion:
    id: str
    ask: str
    fails_when: str


# Every criterion here needs eyes. If one of them could be measured it belongs
# in design_gates.py instead, and moving it there is always the right call.
RUBRIC: list[Criterion] = [
    # --- what the drawing is doing ---------------------------------------
    Criterion("D1",
              "The drawing depicts the ARGUMENT, not the noun in the heading. "
              "(doodles/: 'Draw the joke, not the object.')",
              "A post about collapsing duplicate records illustrated with a "
              "generic database cylinder — the noun, with no argument in it."),
    Criterion("D2",
              "A reader who saw only this image, and never expanded the post, "
              "would come away with the post's actual claim.",
              "A card showing a bomber and the word 'armour', with nothing on "
              "it connecting the picture to sales or to the reader."),
    Criterion("D3",
              "Nothing in the drawing contradicts the point it illustrates.",
              "Damage dots drawn INSIDE the zones the card marks as never hit. "
              "This shipped once on this account and says the opposite of the "
              "argument."),
    Criterion("D4",
              "The shape reads at thumbnail size, before any label does. The "
              "drawing survives being 120px wide in a feed.",
              "A diagram whose meaning depends on reading three 20px labels."),

    # --- what the slide is doing -----------------------------------------
    Criterion("D5",
              "The slide carries one idea. A slide with two headings, or two "
              "unrelated numbers given equal weight, is two slides.",
              "A slide that both defines a tier system and reports the pipeline "
              "it generated."),
    Criterion("D6",
              "The copy on the slide is materially shorter than the same point "
              "in the post. A slide is not a paragraph.",
              "Four full sentences of body copy that could be read aloud as "
              "prose."),
    Criterion("D7",
              "Numbers on the slide carry the same qualifier they carry in the "
              "post, not a rounder or friendlier version.",
              "The post says 41% end to end; the slide says 67%."),

    # --- what the deck is doing ------------------------------------------
    Criterion("D8",
              "Each slide is a step the previous slide required. Swapping any "
              "two adjacent slides would be noticed.",
              "Three consecutive slides that could appear in any order without "
              "the deck reading differently."),
    Criterion("D9",
              "No slide is decoration. Delete any one and the deck is worse.",
              "A slide restating the previous slide's claim with a different "
              "drawing."),
    Criterion("D10",
              "The first slide states the claim, not the category.",
              "'Notes on data enrichment' names the subject and withholds the "
              "claim."),

    # --- doodle coherence -------------------------------------------------
    # A separate pass, because the drawing choice is where this deck goes wrong
    # most often and a deterministic gate can only check lexical overlap.
    # design_gates.py constrains the CHOICE (top 3 of a ranking over the whole
    # catalogue, or a written bridge). These judge whether the bridge holds.
    Criterion("C1",
              "The drawing depicts the slide's actual claim, not one adjacent "
              "to it.",
              "A slide about what lead-gen copy assumes, illustrated with a "
              "price tag whose catalogue entry reads 'The data exists. Somebody "
              "already sells it.' Adjacent, and about a different thing."),
    Criterion("C2",
              "A reader who has never seen the catalogue would read the drawing "
              "the way the slide's `why:` says they will.",
              "A bike shed standing for 'arguing about the wrong variable'. The "
              "author knows the figure; the reader sees a shed."),
    Criterion("C3",
              "The `why:` gives a REASON, not a restatement of the slide with "
              "the drawing's name appended.",
              "'The funnel is here because this slide is about the funnel.'"),
    Criterion("C4",
              "Nothing in the drawing contradicts the slide.",
              "A cold-email envelope on the cover of a post about advertising."),
    Criterion("C5",
              "The drawing carries something the words do not already say. If "
              "the heading states it, the drawing is a duplicate.",
              "A heading reading 'Two options' next to a drawing of two "
              "options."),
    Criterion("C6",
              "A figure was looked for before a plain line was written. If the "
              "slide's proposition has a semblance in kb/10 — metaphorical, "
              "anecdotal, or a named effect of the same shape — it was "
              "considered and either used or rejected on the fit, not skipped.",
              "A slide about attribution shipped with an arrow between two "
              "boxes, while 'Hansel and Gretel's breadcrumbs' sat in the "
              "register saying exactly that."),
    Criterion("C7",
              "Where nothing in the catalogue fitted, a new drawing was made "
              "rather than the nearest miss forced.",
              "A price tag registered as 'The data exists. Somebody already "
              "sells it.' used on a slide about what copy assumes, because it "
              "ranked and nothing better did."),
    Criterion("C8",
              "Marks are consistent across the whole deck: red only ever "
              "annotates and never draws substance, a card with lines always "
              "means the message, and positional conventions hold.",
              "A red S-curve inside a vessel drawing the liquid, in the same "
              "ink that means 'the reviewer's mark' on every other slide."),
    Criterion("C9",
              "The registered `depicts` describes what is actually on the page.",
              "A depicts claiming 'a ring drawn round the leak' when no ring "
              "was drawn, and 'two people arguing' when one figure was."),
    Criterion("C10",
              "Covers and closing slides are held to the same standard as body "
              "pages, including that nothing reads as endorsing one side of an "
              "argument the post says has no wrong side.",
              "A closing card that arrowed into the lead-gen box and crossed "
              "out the demand box, on a post whose thesis is that neither job "
              "is the wrong job."),

    # --- register ---------------------------------------------------------
    Criterion("D11",
              "The hand-drawn register is consistent. Nothing looks like it "
              "came out of a different tool, and the deliberate wrongness is "
              "even across the deck.",
              "One doodle drawn with precise geometric arcs among eleven drawn "
              "loose."),
    Criterion("D12",
              "The drawing is doing work the prose cannot. If a sentence would "
              "carry the same point as well, the drawing is filler.",
              "An arrow between two labelled boxes, where the heading already "
              "says A leads to B."),
]

JUDGE_PROMPT = """You are reviewing the slides of a LinkedIn carousel for a GTM \
engineer's personal account.

The account's position: mechanism over tooling, and success that reproduces \
across verticals. The visual register is deliberately hand-drawn — a diary page, \
black line only, drawings a little wrong on purpose. Loose line is the style, not a \
defect; do not report it as one.

READ THESE IMAGES BEFORE ANSWERING. Use your Read tool on each path:
{paths}

Layout, contrast, overflow, type size and baseline alignment have ALREADY been \
measured by a deterministic pass. Do not grade them. Grade only what needs eyes.

Each criterion is binary. A criterion you are unsure about is a fail — say so in \
`problem` rather than passing it to be safe. Each carries `fails_when`: a \
concrete example, for calibration, not the only way to fail.

For each, return pass true/false, and when false a `problem` naming the slide \
number and what is wrong, and a `fix` describing the replacement drawing or \
wording concretely enough to execute.

Return ONLY JSON:
{{"criteria": [{{"id": "D1", "pass": true, "slide": 0, "problem": "", "fix": ""}}, ...]}}

CRITERIA
{rubric}

SLIDE COPY, as written in the spec (the images are the ground truth; this is
here so you can tell a rendering problem from a copy problem):
---
{copy}
---
"""


def judge(paths: list[pathlib.Path], copy: str, model: str,
          drafted_by: str) -> tuple[dict, str]:
    """Vision judge. The CLI subprocess reads the PNGs off disk with its own
    Read tool, so no image is base64'd into a prompt and no API key is used."""
    rubric = "\n\n".join(f"{c.id}: {c.ask}\n    fails_when: {c.fails_when}"
                         for c in RUBRIC)
    prompt = JUDGE_PROMPT.format(
        paths="\n".join(f"  {p}" for p in paths), rubric=rubric, copy=copy)
    return _run(prompt, model, drafted_by)


def _run(prompt: str, model: str, drafted_by: str) -> tuple[dict, str]:
    """The CLI call, its auth-failure detection and its JSON extraction all live
    in `gauntlet.judge`. This used to be a verbatim copy of them."""
    return G.run_judge(prompt, model, drafted_by, RUBRIC)


# --- the independent verdict, required ------------------------------------
# A judge you choose to run is a recommendation. This makes it construction:
# the deck is UNJUDGED until a separate agent's verdict is on disk AND that
# verdict is bound to the exact bytes it saw. Change one word of copy or one
# line of a drawing and the fingerprint moves, so the old pass stops counting.
# There is no flag to skip it.

JUDGED = ROOT / "out" / "gauntlet" / "judge"


def slide_fingerprints(spec_path: pathlib.Path) -> dict[int, str]:
    """One fingerprint per drawn slide, not one for the deck.

    A whole-deck hash meant every round re-judged every slide, including the
    four that had already passed twice. Six rounds of that is most of the token
    cost of this loop. A slide's verdict now carries forward until THAT slide's
    drawing or claim changes, so a round judges only what moved.

    The hash covers the rendered PNG (the drawing), the doodle names, and the
    `why` (the claim). Change any of them and that slide needs re-judging;
    change a neighbour and it does not.
    """
    import hashlib
    import yaml as _y
    spec = _y.safe_load(spec_path.read_text(encoding="utf-8"))
    folder = (f"post{spec['post']:02d}"
              if spec_path.stem == f"post-{spec['post']:02d}" else spec_path.stem)
    out = {}
    for i, s in enumerate(spec["slides"], 1):
        names = ([s["doodle"]] if s.get("doodle") else list(s.get("doodles", [])))
        if not names:
            continue
        h = hashlib.sha256()
        # The slide's whole spec block, not just the doodle names and the why:
        # hashing the PNG alone let a spec edit slip through until someone
        # happened to re-render, so the verdict could outlive the claim it
        # judged. The PNG still goes in, to catch a change in the drawing CODE
        # that leaves the spec untouched.
        h.update(_y.safe_dump(s, sort_keys=True).encode())
        png = ROOT / "out" / folder / f"slide-{i:02d}.png"
        if png.exists():
            h.update(png.read_bytes())
        out[i] = h.hexdigest()[:12]
    return out


def verdict_for(spec_path: pathlib.Path) -> tuple[dict | None, str]:
    """Assemble a deck verdict from per-slide ones, carrying forward passes."""
    fps = slide_fingerprints(spec_path)
    d = JUDGED / spec_path.stem
    slides, missing = [], []
    for n, fp in sorted(fps.items()):
        f = d / f"slide-{n:02d}-{fp}.json"
        if f.exists():
            slides.append(json.loads(f.read_text(encoding="utf-8")))
        else:
            missing.append(n)
    if missing:
        stale = len(list(d.glob("slide-*.json"))) if d.exists() else 0
        return None, (f"slide(s) {', '.join(map(str, missing))} have no current "
                      f"verdict" + (f"; {stale} verdict(s) on file are for "
                                    f"earlier versions" if stale else ""))
    return ({"slides": slides,
             "creator_agent": slides[0].get("creator_agent"),
             "judge_agent": slides[0].get("judge_agent")},
            ",".join(f"{n}:{fp}" for n, fp in sorted(fps.items())))


def record_verdict(spec_path: pathlib.Path, src: pathlib.Path) -> str:
    """Store each slide's verdict under that slide's own fingerprint."""
    v = json.loads(src.read_text(encoding="utf-8"))
    fps = slide_fingerprints(spec_path)
    d = JUDGED / spec_path.stem
    d.mkdir(parents=True, exist_ok=True)
    n_written = 0
    for s in v.get("slides", []):
        n = s.get("slide")
        if n not in fps:
            continue
        s = {**s, "creator_agent": v.get("creator_agent"),
             "judge_agent": v.get("judge_agent")}
        (d / f"slide-{n:02d}-{fps[n]}.json").write_text(
            json.dumps(s, indent=2), encoding="utf-8")
        n_written += 1
    return f"{n_written} slide verdict(s) -> {d.relative_to(ROOT)}"


def packet(it: G.Iteration, findings: list[D.Finding]) -> str:
    out = [f"DESIGN REVISION PACKET — {it.source}, iteration {it.n}", ""]
    err = [f for f in findings if f.severity == "error"]
    warn = [f for f in findings if f.severity != "error"]
    if err:
        out.append("MEASURED — these block the deck. Not negotiable.")
        for f in err:
            out.append(f"  [{f.check}] slide {f.slide:02d}  {f.message}")
        out.append("")
    failed = [c for c in it.judge.get("criteria", []) if not c.get("pass")]
    if failed:
        out.append(f"JUDGE ({it.independence}) — problems and replacements.")
        for c in failed:
            s = f" slide {c['slide']}" if c.get("slide") else ""
            out.append(f"  [{c['id']}]{s} {c.get('problem', '').strip()}")
            if c.get("fix"):
                out.append(f"      -> {c['fix'].strip()}")
        out.append("")
    passed = [c["id"] for c in it.judge.get("criteria", []) if c.get("pass")]
    if passed:
        out.append("ALREADY PASSING — do not break these while fixing the above:")
        out.append("  " + " · ".join(passed))
        out.append("")
    if it.judge.get("unscored"):
        out.append("NOT SCORED — unknown, not passing:")
        out.append("  " + " · ".join(it.judge["unscored"]))
        out.append("")
    if warn:
        out.append("WARNINGS — look, do not necessarily act:")
        for f in warn:
            out.append(f"  [{f.check}] slide {f.slide:02d}  {f.message[:104]}")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec", nargs="?")
    ap.add_argument("--rank", metavar="SLUG")
    ap.add_argument("--audit", action="store_true")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--judge-model", default="haiku")
    ap.add_argument("--drafted-by", default="opus")
    ap.add_argument("--record", metavar="JSON",
                    help="store an independent judge verdict against "
                         "this deck's current fingerprint")
    a = ap.parse_args(argv)

    if a.audit:
        print(G.audit())
        return 0
    if a.record:
        src = pathlib.Path(a.spec if pathlib.Path(a.spec).is_absolute()
                           else ROOT / a.spec)
        print(f"  recorded {record_verdict(src, pathlib.Path(a.record))}")
        return 0
    if a.rank:
        its = G.load_all(a.rank)
        if not its:
            print(f"no iterations stored for {a.rank!r}", file=sys.stderr)
            return 1
        for i in G.rank(its):
            flag = "clean" if i.clean else f"{len(i.gate_errors)} error(s)"
            score = (f"{i.judged_pass}/{i.judged_total}" if i.judged_total
                     else "unjudged")
            print(f"  iter {i.n:02d}  {flag:<16} judge {score:<8} {i.independence}")
        best = G.rank(its)[0]
        print(f"\n  ship iteration {best.n:02d}"
              + ("" if best.clean else "  — still trips a gate"))
        return 0 if best.clean else 1
    if not a.spec:
        ap.print_help()
        return 1

    src = pathlib.Path(a.spec)
    if not src.is_absolute():
        src = ROOT / a.spec
    if not src.exists():
        print(f"no such spec: {src}", file=sys.stderr)
        return 1

    copy = L.copy_of(str(src), src.read_text(encoding="utf-8"))
    print("  rendering and measuring …")
    findings, measures = D.run(src)
    err = [asdict(f) for f in findings if f.severity == "error"]
    warn = [asdict(f) for f in findings if f.severity != "error"]

    # The judge grades the rendered PNGs, which render_diary.py has written.
    post = json_post(src)
    # Must match render_diary's folder rule, or a variant spec judges the
    # other treatment's slides.
    folder = (f"post{post:02d}" if src.stem == f"post-{post:02d}"
              else src.stem)
    pngs = sorted((ROOT / "out" / folder).glob("slide-*.png"))
    jr, indep = ({}, "UNJUDGED")
    if a.judge_model != "" and pngs:
        print(f"  judging {len(pngs)} slide(s) with {a.judge_model} …")
        jr, indep = judge(pngs, copy, a.judge_model, a.drafted_by)
    elif not pngs:
        jr = {"error": "no rendered slides found — run render_diary.py first"}

    slug = f"design-{src.stem}"
    n = len(G.load_all(slug)) + 1
    it = G.Iteration(n=n, stamp=datetime.now().isoformat(timespec="seconds"),
                     source=str(src.relative_to(ROOT)), text=copy,
                     gate_errors=err, gate_warnings=warn, judge=jr,
                     independence=indep)
    p = G.store(it, slug)

    print()
    print(packet(it, findings))
    if "error" in jr:
        print(f"\n  JUDGE DID NOT RUN: {jr['error'] or '(no detail)'}")
        print("  Measured gates still applied. Treat this run as gates-only.")
    print(f"\n  stored {p.relative_to(ROOT)}")

    if a.calibrate:
        print("\n  CALIBRATION — findings recorded, run not failed.")
        return 0
    if err:
        print(f"\n  {len(err)} measured error(s). Not shippable.")
        return 1
    # Measured-clean is NOT shippable. An independent agent has to have looked
    # at these exact bytes. There is no flag to skip this.
    v, note = verdict_for(src)
    if v is None:
        print(f"\n  measured gates clean, but UNJUDGED — {note}.")
        print("  Run the doodle-coherence judge as a separate agent, then:")
        print(f"    python tools/design_gauntlet.py {a.spec} --record <its.json>")
        return 1
    # Separate entities, checked. A verdict signed by whoever made the drawings
    # is self-grading with extra steps, which is the whole failure this loop
    # exists to prevent.
    creator, judge_id = v.get("creator_agent"), v.get("judge_agent")
    if not creator or not judge_id:
        print(f"\n  measured gates clean, but the verdict does not name both "
              f"entities (creator_agent={creator!r}, judge_agent={judge_id!r}). "
              f"Not shippable.")
        return 1
    if creator == judge_id:
        print(f"\n  measured gates clean, but {creator!r} both created and "
              f"judged this deck. Not shippable.")
        return 1
    # A verdict that carries a bare "keep" is a rubber stamp. Every criterion
    # has to have been answered, per slide, or the judge did not judge.
    need = {c.id for c in RUBRIC if c.id.startswith("C")}
    for s in v.get("slides", []):
        missing = need - {k for k in s if k in need}
        if missing:
            print(f"\n  measured gates clean, but slide {s.get('slide')}'s "
                  f"verdict answers no criterion {', '.join(sorted(missing))}. "
                  f"A bare keep is a rubber stamp. Not shippable.")
            return 1
    bad = [s for s in v.get("slides", []) if s.get("verdict") == "replace"]
    if bad:
        print(f"\n  measured gates clean, but the independent judge rejected "
              f"slide(s) {', '.join(str(s['slide']) for s in bad)}. Not shippable.")
        return 1
    print(f"\n  measured gates clean; independent judge passed all "
          f"{len(v.get('slides', []))} drawn slide(s) at fingerprint {note}")
    return 0


def json_post(src: pathlib.Path) -> int:
    import yaml
    return yaml.safe_load(src.read_text(encoding="utf-8"))["post"]


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
