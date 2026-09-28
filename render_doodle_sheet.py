"""Render every doodle in the catalogue onto sheets you can actually look at.

    python render_doodle_sheet.py

Writes out/doodles/sheet-NN.png and doodle-catalogue.pdf. Each cell shows the
drawing at a common size with its name, tags and what it depicts, so picking one
for a slide is a matter of browsing rather than reading source.
"""
from __future__ import annotations

import base64
import math
import pathlib

from PIL import Image
from playwright.sync_api import sync_playwright

import doodles

ROOT = pathlib.Path(__file__).resolve().parent
OUT = ROOT / "out" / "doodles"
FONT = ROOT / "assets" / "fonts" / "DiaryOfAWimpyKidFontRegular.ttf"

W, H = 1400, 1800
COLS, ROWS = 3, 3
CELL = 18


def sheet(fb: str, items: list[doodles.Doodle], page: int, pages: int) -> str:
    cells = []
    for d in items:
        # normalise: fit the drawing inside a fixed box whatever its ratio
        box_w, box_h = 320, 200
        w = min(box_w, int(box_h / max(d.ratio, 0.01)))
        cells.append(f"""
        <div class="cell">
          <div class="art">{d(w)}</div>
          <div class="name">{d.name}</div>
          <div class="tags">{' · '.join(d.tags)}</div>
          <div class="says">{d.depicts}</div>
        </div>""")
    while len(cells) < COLS * ROWS:
        cells.append('<div class="cell empty"></div>')
    return f"""<!doctype html><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
@font-face{{font-family:'Hand';src:url(data:font/ttf;base64,{fb}) format('truetype');
 font-display:block}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:#faf8eb;font-family:'Hand',system-ui,sans-serif;color:#111;
 padding:54px 46px 40px;display:flex;flex-direction:column}}
.hd{{font-size:52px;margin-bottom:6px}}
.sub{{font-size:26px;opacity:.55;margin-bottom:26px}}
.grid{{flex:1;display:grid;grid-template-columns:repeat({COLS},1fr);
 grid-template-rows:repeat({ROWS},1fr);gap:{CELL}px}}
.cell{{border:3px solid #111;border-radius:8px;padding:16px 14px 14px;
 display:flex;flex-direction:column;align-items:center;text-align:center;
 background:#fffdf3}}
.cell.empty{{border-style:dashed;opacity:.25}}
.art{{flex:1;display:flex;align-items:center;justify-content:center;
 width:100%;overflow:hidden}}
.name{{font-size:32px;margin-top:6px}}
.tags{{font-size:21px;opacity:.5;letter-spacing:.04em}}
.says{{font-size:22px;opacity:.78;line-height:1.24;margin-top:6px}}
.ft{{margin-top:22px;font-size:24px;opacity:.5;display:flex;
 justify-content:space-between}}
</style><body>
<div class="hd">Doodle catalogue</div>
<div class="sub">{len(doodles.all_doodles())} drawings &nbsp;·&nbsp; {', '.join(f'{k} {v}' for k, v in doodles.tags().items())}</div>
<div class="grid">{''.join(cells)}</div>
<div class="ft"><span>doodles/catalogue.py</span><span>sheet {page} of {pages}</span></div>
</body>"""


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    fb = base64.b64encode(FONT.read_bytes()).decode()
    items = doodles.all_doodles()
    per = COLS * ROWS
    pages = math.ceil(len(items) / per)
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for i in range(pages):
            pg.set_content(sheet(fb, items[i * per:(i + 1) * per], i + 1, pages),
                           wait_until="load")
            pg.evaluate("document.fonts.ready")
            out = OUT / f"sheet-{i + 1:02d}.png"
            pg.screenshot(path=str(out),
                          clip={"x": 0, "y": 0, "width": W, "height": H})
            paths.append(out)
            print(f"  rendered {out.name}")
        b.close()
    imgs = [Image.open(q).convert("RGB") for q in paths]
    pdf = OUT / "doodle-catalogue.pdf"
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=96.0)
    print(f"\n  {len(items)} doodles on {pages} sheets -> {pdf.name}")
    print("  tags:", ", ".join(f"{k}({v})" for k, v in doodles.tags().items()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
