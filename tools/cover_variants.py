"""Render the same cover several ways and tile them for comparison.

    python tools/cover_variants.py content/post-04.yml

Writes out/<post>/cover-variants.png. Deciding between cover treatments by
describing them does not work; deciding by looking at them side by side does.
Edit VARIANTS to change what gets compared.
"""
from __future__ import annotations

import pathlib
import sys

import yaml
from PIL import Image, ImageDraw
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import render_diary as R  # noqa: E402

# (label, doodle names, widths)
VARIANTS = [
    ("A — streetlight effect", ["streetlight_search"], [700]),
    ("B — filing full of people", ["filing_full_of_people"], [480]),
    ("C — no art at all", [], []),
]

THUMB_W = 430
GAP = 22
PAD = 26
BG = (233, 207, 196)


def main(argv: list[str]) -> int:
    src = pathlib.Path(argv[0] if argv else "content/post-04.yml")
    if not src.is_absolute():
        src = R.ROOT / src
    spec = yaml.safe_load(src.read_text(encoding="utf-8"))
    series = spec["series"]
    cover_slide = next(s for s in spec["slides"] if s["kind"] == "cover")

    out = R.ROOT / "out" / f"post{spec['post']:02d}"
    out.mkdir(parents=True, exist_ok=True)
    fb = R.b64(R.FONT)

    shots = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": R.W, "height": R.H},
                        device_scale_factor=1)
        for i, (label, names, widths) in enumerate(VARIANTS, 1):
            s = dict(cover_slide, doodles=names, widths=widths)
            pg.set_content(R.cover(fb, s, series), wait_until="load")
            pg.evaluate("document.fonts.ready")
            f = out / f"cover-{chr(96 + i)}.png"
            pg.screenshot(path=str(f),
                          clip={"x": 0, "y": 0, "width": R.W, "height": R.H})
            shots.append((label, f))
            print(f"  rendered {f.name}  {label}")
        b.close()

    th = int(THUMB_W * R.H / R.W)
    sheet = Image.new("RGB",
                      (PAD * 2 + len(shots) * THUMB_W + (len(shots) - 1) * GAP,
                       PAD * 2 + th + 30), BG)
    d = ImageDraw.Draw(sheet)
    for i, (label, f) in enumerate(shots):
        x = PAD + i * (THUMB_W + GAP)
        sheet.paste(Image.open(f).convert("RGB").resize((THUMB_W, th),
                                                        Image.LANCZOS), (x, PAD))
        d.rectangle([x, PAD, x + THUMB_W - 1, PAD + th - 1],
                    outline=(17, 17, 17), width=2)
        d.text((x + 4, PAD + th + 8), label, fill=(60, 40, 34))

    dest = out / "cover-variants.png"
    sheet.save(dest)
    print(f"\n  {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
