"""Grow any viewBox that is clipping its own drawing, by measurement.

    python tools/refit_viewboxes.py --dry-run
    python tools/refit_viewboxes.py

Adding three hairs to `_head` and a displacement filter to `svg()` pushed ink
past the edge on 22 drawings at once. Hand-editing 22 viewBox strings is the
wrong fix: the next change to a shared helper breaks a different 22, and the
only reason anyone noticed this time is that `tools/doodle_gates.py` happened
to exist.

So: render each drawing, find where the ink actually is, map back into viewBox
units and grow the box until it contains the ink with a margin.

The aspect ratio is PRESERVED. Each Doodle also carries `ratio` (height/width)
which the renderer uses to size the element, and `svg()` letterboxes with the
default xMidYMid meet — so refitting to the ink bbox alone would silently
change the size of every doodle already placed on a slide. Growing the existing
box symmetrically keeps `ratio` honest.
"""
from __future__ import annotations

import argparse
import io
import pathlib
import re
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import doodles  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAPER = (250, 248, 235)
SHOT = 460           # px to measure at; bigger is a finer grid in user units
MARGIN = 0.035       # clear space as a fraction of the box's larger side


def ink_bbox_px(img: Image.Image):
    px = img.load()
    w, h = img.size
    x0 = y0 = 10 ** 9
    x1 = y1 = -1
    for y in range(h):
        for x in range(w):
            if sum(abs(px[x, y][i] - PAPER[i]) for i in range(3)) > 96:
                x0 = min(x0, x); x1 = max(x1, x)
                y0 = min(y0, y); y1 = max(y1, y)
    return None if x1 < 0 else (x0, y0, x1, y1)


def refit(d, pg) -> tuple[str, str] | None:
    """Return (old_vb, new_vb) if the box needs growing."""
    svg = d(SHOT)
    m = re.search(r'viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"', svg)
    if not m:
        return None
    vx, vy, vw, vh = (float(g) for g in m.groups())
    pg.set_content(f'<body style="margin:0;background:rgb(250,248,235)">'
                   f'<div style="display:inline-block">{svg}</div></body>')
    el = pg.query_selector("div")
    img = Image.open(io.BytesIO(el.screenshot())).convert("RGB")
    bb = ink_bbox_px(img)
    if not bb:
        return None
    W, H = img.size
    # xMidYMid meet: uniform scale, centred, with letterboxing on one axis.
    s = min(W / vw, H / vh)
    ox, oy = (W - vw * s) / 2, (H - vh * s) / 2
    ux0 = vx + (bb[0] - ox) / s
    uy0 = vy + (bb[1] - oy) / s
    ux1 = vx + (bb[2] - ox) / s
    uy1 = vy + (bb[3] - oy) / s

    pad = MARGIN * max(vw, vh)
    nx0, ny0 = min(vx, ux0 - pad), min(vy, uy0 - pad)
    nx1, ny1 = max(vx + vw, ux1 + pad), max(vy + vh, uy1 + pad)

    # Restore the original aspect by growing the short axis symmetrically.
    nw, nh = nx1 - nx0, ny1 - ny0
    aspect = vw / vh
    if nw / nh < aspect:
        grow = aspect * nh - nw
        nx0 -= grow / 2; nw += grow
    else:
        grow = nw / aspect - nh
        ny0 -= grow / 2; nh += grow

    old = f"{m.group(1)} {m.group(2)} {m.group(3)} {m.group(4)}"
    new = f"{nx0:.0f} {ny0:.0f} {nw:.0f} {nh:.0f}"
    return None if old == new else (old, new)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)

    changes: list[tuple[str, str, str]] = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 700, "height": 700})
        for d in doodles.all_doodles():
            r = refit(d, pg)
            if r:
                changes.append((d.name, *r))
        b.close()

    if not changes:
        print("  every viewBox already contains its drawing")
        return 0
    for name, old, new in changes:
        print(f"  {name:26} {old!r} -> {new!r}")
    if a.dry_run:
        print(f"\n  {len(changes)} would change (dry run)")
        return 0

    srcs = {f: f.read_text(encoding="utf-8")
            for f in (ROOT / "doodles").glob("*.py")}
    applied = 0
    for name, old, new in changes:
        for f, t in srcs.items():
            # Anchored on the function body, so two drawings sharing a viewBox
            # string cannot have one edit land on the other.
            pat = re.compile(rf'(def {re.escape(name)}\(.*?)"{re.escape(old)}"',
                             re.S)
            t2, n = pat.subn(rf'\g<1>"{new}"', t, count=1)
            if n:
                srcs[f] = t2
                applied += 1
                break
    for f, t in srcs.items():
        f.write_text(t, encoding="utf-8")
    print(f"\n  refitted {applied} of {len(changes)}")
    return 0 if applied == len(changes) else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
