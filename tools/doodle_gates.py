"""Is the catalogue actually usable? Measured, not assumed.

    python tools/doodle_gates.py
    python tools/doodle_gates.py --fix-report     # print suggested viewBoxes

A drawing catalogue is only worth having if picking one off the shelf is safe.
These are the ways a drawing is unusable even though it renders:

  clipped        ink touching the edge of its own viewBox. Adding three hairs
                 to every head pushed a dozen drawings past their top edge at
                 once — and nothing would have said so.
  blank          renders, draws almost nothing. A typo in a path `d` produces
                 a valid SVG that is simply empty.
  mush           at the size LinkedIn actually serves it, the drawing is a
                 solid blob. A diagram that only works at 500px is not usable
                 on a card the feed shows at 180px.
  depicts        the line must say what the drawing MEANS. "A filing cabinet"
                 is furniture; the catalogue's whole rule is draw the joke.
  tags           an untagged drawing cannot be found, so it does not exist.

The feed figure: LinkedIn serves a 1080px card about 500px wide on desktop, so
a drawing placed at slide width W lands at W * 500/1080 device pixels. Each
drawing is checked at every size the slides actually serve it at, read off
content/post-*.yml; a drawing no slide uses is checked at 200.

That used to be a flat 200 for everything, and it passed `person_eureka`
blind — at slide width 240 it is served at 111px, a size the gate never
looked at.
"""
from __future__ import annotations

import argparse
import io
import pathlib
import sys

import yaml
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import doodles  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

FEED_PX = 200          # what the drawing is worth at feed scale
EDGE = 2               # px of margin that must stay clear of ink
INK_MIN = 0.008        # below this it is blank
INK_MAX = 0.42         # above this it is a blob at feed size
PAPER = (250, 248, 235)

# Words that describe the object rather than the point. A depicts made only of
# these is a label, not a caption.
NOUNY = {"a", "an", "the", "of", "and", "in", "on", "with", "to"}


def shoot(pg, d, px: int) -> Image.Image:
    pg.set_content(f'<body style="margin:0;background:rgb(250,248,235)">'
                   f'<div style="display:inline-block">{d(px)}</div></body>')
    el = pg.query_selector("div")
    return Image.open(io.BytesIO(el.screenshot())).convert("RGB")


def mask(img: Image.Image):
    px = img.load()
    w, h = img.size
    return w, h, [[sum(abs(px[x, y][i] - PAPER[i]) for i in range(3)) > 96
                   for x in range(w)] for y in range(h)]


def check(d, pg, px: int = FEED_PX) -> list[str]:
    out: list[str] = []
    img = shoot(pg, d, px)
    w, h, m = mask(img)
    ink = sum(sum(r) for r in m) / (w * h)

    if ink < INK_MIN:
        out.append(f"blank — {ink:.3%} ink at {px}px, the path is probably "
                   f"malformed")
    elif ink > INK_MAX:
        out.append(f"mush — {ink:.1%} ink at {px}px, reads as a solid blob")

    edges = {
        "top": any(m[y][x] for y in range(EDGE) for x in range(w)),
        "bottom": any(m[h - 1 - y][x] for y in range(EDGE) for x in range(w)),
        "left": any(m[y][x] for y in range(h) for x in range(EDGE)),
        "right": any(m[y][w - 1 - x] for y in range(h) for x in range(EDGE)),
    }
    hit = [s for s, v in edges.items() if v]
    if hit:
        out.append(f"clipped at {px}px — ink touches the {', '.join(hit)} of "
                   f"its viewBox")

    # The first version of this compared d.ratio against the width/height that
    # svg() emits — but svg() computes height as int(w * ratio), so it was
    # comparing a number with itself and could differ by at most 1/400. It
    # never fired, and it was believed for a whole pass. The letterbox is the
    # declared ratio against the VIEWBOX's own aspect: SVG fits the viewBox
    # inside the box with preserveAspectRatio, so when they disagree the
    # difference is blank paper and the drawing renders smaller than the space
    # reserved for it.
    import re as _re
    vb = _re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"', d(400))
    if vb:
        vw, vh = float(vb.group(3)), float(vb.group(4))
        if vw > 0:
            aspect = vh / vw
            if abs(aspect - d.ratio) > 0.02:
                waste = 1 - min(d.ratio, aspect) / max(d.ratio, aspect)
                out.append(f"letterboxed — @doodle declares ratio {d.ratio} but "
                           f"the viewBox aspect is {aspect:.3f}, so {waste:.0%} "
                           f"of the rendered box is blank paper and the drawing "
                           f"is served smaller than the space reserved for it.")

    dep = (d.depicts or "").strip()
    if len(dep) < 18:
        out.append(f"depicts too short: {dep!r}")
    elif not dep.endswith((".", "?", "!")):
        out.append("depicts is not a sentence (no full stop)")
    else:
        words = [x.lower().strip(".,") for x in dep.split()]
        if len(words) <= 4 and all(x in NOUNY or x == d.name.split("_")[0]
                                   for x in words):
            out.append(f"depicts names the object, not the point: {dep!r}")
    if not d.tags:
        out.append("no tags — cannot be found by search()")

    # The reference rule. Vatsal, 2026-10-06, after `straw_bundle` was drawn
    # twice from imagination: once as a barcode behind a leaf, once as a
    # vertical hourglass with wheat ears. Neither was a bundle of straw,
    # because neither was drawn from one.
    #
    # Enforced rather than advised: a drawing added after the rule must record
    # what its form was checked against. The pre-existing 128 are frozen in
    # tools/doodle_baseline.txt and exempt — that file is a closed list, so the
    # exemption cannot grow.
    if d.name not in _baseline() and not (d.ref or "").strip():
        out.append("no ref — this drawing postdates the reference rule and "
                   "must record what its form was checked against. Search the "
                   "object plus 'doodle', look at how it is actually drawn, "
                   "then put that in ref= on the @doodle decorator.")
    return out


def _baseline() -> set[str]:
    f = ROOT / "tools" / "doodle_baseline.txt"
    if not f.exists():
        return set()
    return {ln.strip() for ln in f.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.startswith("#")}



def components(m, w, h):
    """Connected blobs of ink, biggest first. A drawing that reads is a few
    joined shapes; a drawing that does not is confetti."""
    seen = [[False] * w for _ in range(h)]
    out = []
    for y0 in range(h):
        for x0 in range(w):
            if not m[y0][x0] or seen[y0][x0]:
                continue
            stack, n = [(x0, y0)], 0
            seen[y0][x0] = True
            while stack:
                x, y = stack.pop()
                n += 1
                for dx in (-1, 0, 1):
                    for dy in (-1, 0, 1):
                        a, b = x + dx, y + dy
                        if 0 <= a < w and 0 <= b < h and m[b][a] and not seen[b][a]:
                            seen[b][a] = True
                            stack.append((a, b))
            out.append(n)
    return sorted(out, reverse=True)


def stats(d, pg) -> tuple[float, list[str]]:
    """What a machine can see about a drawing at feed size. NOT a quality score.

    This was built as a quality ranker and the benchmark falsified it. Scored
    against `same_crack_now_named` — the first drawing on this account Vatsal
    called a real success — it returns 0.36, worse than every drawing it flags
    as bad. That drawing is two panels holding a crack, a figure, a sight line,
    an arrow and a word, so "one dominant mass, few fragments" reads it as
    confetti.

    The proxies measure SIMPLICITY, and simplicity is not quality. Ranking the
    catalogue by this would have pushed every drawing away from the one he
    liked. Kept as description, renamed so nobody mistakes it for a verdict:
    a low number means busy, which is sometimes exactly right.
    """
    img = shoot(pg, d, FEED_PX)
    w, h, m = mask(img)
    ink = sum(sum(r) for r in m) / (w * h)
    comps = components(m, w, h)
    if not comps:
        return 0.0, ["no ink at feed size"]
    total = sum(comps)
    notes, penalty = [], 0.0

    # confetti: many small disconnected marks and no dominant shape
    frag = [c for c in comps if c / total < 0.03]
    if len(frag) > 12:
        penalty += min(0.4, 0.02 * (len(frag) - 12))
        notes.append(f"{len(frag)} fragments under 3% of the ink — reads as "
                     f"scatter rather than a subject")
    # no dominant mass: nothing carries the drawing
    if comps[0] / total < 0.30:
        penalty += 0.30
        notes.append(f"largest shape is only {comps[0] / total:.0%} of the ink; "
                     f"nothing is the subject")
    if ink < 0.02:
        penalty += 0.20
        notes.append(f"{ink:.1%} ink at {FEED_PX}px — too faint to register")
    elif ink > 0.22:
        penalty += 0.20
        notes.append(f"{ink:.1%} ink at {FEED_PX}px — fuses into a blob")
    return max(0.0, 1.0 - penalty), notes


CARD_PX = 1080         # the card as rendered
SERVED_PX = 500        # what LinkedIn serves that card at on desktop


def served_sizes() -> dict[str, set[int]]:
    """The size each drawing is ACTUALLY served at, read off the slides.

    Checking everything at a flat 200 passed `person_eureka` blind: at slide
    width 240 it lands at 111 device px, while every other post-07 drawing
    lands at 167-185. The gate said "usable" about a size the drawing is never
    served at, which is the kind of gate that is worse than none because it is
    trusted. Drawings no slide uses keep the 200px default — there is no
    better number for them until something puts them on a page.
    """
    # ponytail: this fixes the SIZE, not the test. The size-dependent checks
    # are ink density and edge contact, which catch a drawing that has gone to
    # a blob — 7 of 119 trip at 60px, none at 111 or 200. They do not measure
    # legibility, and the `stats` scorer below is the record of what happens
    # when you try: it ranked the benchmark drawing worst in the catalogue,
    # because every machine proxy for "reads well" is really a proxy for
    # "simple". Until something better exists, a judge's eye is the legibility
    # check and this gate only catches the catastrophic case.
    out: dict[str, set[int]] = {}
    for spec in sorted((ROOT / "content").glob("post-*.yml")):
        doc = yaml.safe_load(spec.read_text(encoding="utf-8")) or {}
        for s in doc.get("slides") or []:
            pairs = [(s.get("doodle"), s.get("width"))]
            pairs += list(zip(s.get("doodles") or [], s.get("widths") or []))
            for name, w in pairs:
                if name and w:
                    out.setdefault(name, set()).add(
                        round(w * SERVED_PX / CARD_PX))
    return out


# RED DISCIPLINE IS NOT GATED HERE, and the attempt is recorded so nobody
# spends the afternoon again. The rule is that accent annotates and never
# draws substance, and lands ON the mark it judges. Two proxies were measured
# against the drawings a judge had already classified:
#
#   red as a share of all ink — the benchmark `same_crack_now_named` sits at
#   11.5%, while two of the three drawings failed for red-draws-substance come
#   in BELOW it (goodhart_gauge 10.2%, cobra_effect 11.3%), and the legitimate
#   all-red annotation `circle_scribble` is 95.3%. No threshold separates them.
#
#   distance from each red component to the nearest black ink — the benchmark
#   and the failures both measure 1px. Only cobra_effect separates, at 14px.
#
# Neither discriminates, so neither ships: a gate that cannot fail is worse
# than none, which is exactly how the ratio check went unnoticed for a whole
# pass while comparing a number against itself. Red stays a judge criterion.


def run() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    sizes = served_sizes()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 640, "height": 640})
        for d in doodles.all_doodles():
            probs: list[str] = []
            for px in sorted(sizes.get(d.name) or {FEED_PX}):
                for pr in check(d, pg, px):
                    if pr not in probs:      # ratio/depicts/tags repeat per size
                        probs.append(pr)
            if probs:
                found[d.name] = probs
        b.close()
    return found


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--stats", action="store_true",
                    help="describe every drawing at feed size: busyness and "
                         "mass distribution. NOT a quality ranking — the "
                         "benchmark drawing scores worst on it")
    a = ap.parse_args(argv)
    if a.stats:
        rows = []
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 640, "height": 640})
            for d in doodles.all_doodles():
                s, notes = stats(d, pg)
                rows.append((s, d.name, notes))
            b.close()
        rows.sort()
        bench = next((r for r in rows if r[1] == "same_crack_now_named"), None)
        print("  NOT a quality ranking — the benchmark drawing scores worst.")
        print("  Low means busy. Busy is sometimes right.\n")
        for s, n, notes in rows:
            if s >= 1.0:
                continue
            print(f"  {s:.2f}  {n}")
            for x in notes:
                print(f"          {x}")
        good = sum(1 for s, _, _ in rows if s >= 1.0)
        print(f"\n  {good}/{len(rows)} are simple by this measure"
              + (f". The benchmark scores {bench[0]:.2f} — which is exactly why "
                 f"this cannot rank quality." if bench else ""))
        return 0

    found = run()
    n = len(doodles.all_doodles())
    if not found:
        print(f"  clean: all {n} doodles are usable")
        return 0
    for name, probs in sorted(found.items()):
        print(f"  {name}")
        for pr in probs:
            print(f"      {pr}")
    print(f"\n  {len(found)} of {n} doodles have problems")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
