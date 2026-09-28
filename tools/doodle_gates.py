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

The feed figure: a doodle occupies roughly 380-560px inside a 1080px card, and
LinkedIn serves that card about 500px wide on desktop. So the drawing lands at
roughly 180-260 device pixels. Everything here is checked at 200.
"""
from __future__ import annotations

import argparse
import io
import pathlib
import sys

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


def check(d, pg) -> list[str]:
    out: list[str] = []
    img = shoot(pg, d, FEED_PX)
    w, h, m = mask(img)
    ink = sum(sum(r) for r in m) / (w * h)

    if ink < INK_MIN:
        out.append(f"blank — {ink:.3%} ink at {FEED_PX}px, the path is probably "
                   f"malformed")
    elif ink > INK_MAX:
        out.append(f"mush — {ink:.1%} ink at feed size, reads as a solid blob")

    edges = {
        "top": any(m[y][x] for y in range(EDGE) for x in range(w)),
        "bottom": any(m[h - 1 - y][x] for y in range(EDGE) for x in range(w)),
        "left": any(m[y][x] for y in range(h) for x in range(EDGE)),
        "right": any(m[y][w - 1 - x] for y in range(h) for x in range(EDGE)),
    }
    hit = [s for s, v in edges.items() if v]
    if hit:
        out.append(f"clipped — ink touches the {', '.join(hit)} of its viewBox")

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
    return out


def run() -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 640, "height": 640})
        for d in doodles.all_doodles():
            probs = check(d, pg)
            if probs:
                found[d.name] = probs
        b.close()
    return found


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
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
