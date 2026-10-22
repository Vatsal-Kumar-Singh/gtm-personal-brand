"""Render the whole catalogue as contact sheets you can actually look at.

    python tools/contact_sheet.py

An earlier version of this was deleted in the ponytail cut as unused. It turned
out to be the only way to answer "show me the catalogue", so it is back — at a
third of the size, with no options nobody asked for.

Sheets are capped at 40 drawings so each one stays legible at a glance; every
cell carries the name, because a drawing you cannot name is a drawing you
cannot pick.
"""
from __future__ import annotations

import pathlib
import sys

from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import doodles  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "doodles"
PER_SHEET = 40
COLS = 8
CELL = 210


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    all_d = sorted(doodles.all_doodles(), key=lambda d: d.name)
    sheets = [all_d[i:i + PER_SHEET] for i in range(0, len(all_d), PER_SHEET)]
    made = []

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": COLS * CELL + 40, "height": 1000})
        for n, batch in enumerate(sheets, 1):
            cells = []
            for d in batch:
                # fit the drawing inside the cell whichever way it is long
                w = CELL - 30 if d.ratio <= 1 else int((CELL - 54) / d.ratio)
                cells.append(
                    f'<div style="width:{CELL}px;display:inline-block;'
                    f'vertical-align:top;text-align:center;padding:6px 0">'
                    f'<div style="height:{CELL - 46}px;display:flex;'
                    f'align-items:center;justify-content:center">{d(w)}</div>'
                    f'<div style="font:11px ui-monospace,monospace;color:#333;'
                    f'word-break:break-all;padding:0 4px">{d.name}</div></div>')
            pg.set_content(
                f'<body style="margin:0;padding:18px;background:rgb(250,248,235);'
                f'width:{COLS * CELL}px">'
                f'<div style="font:600 15px ui-monospace,monospace;color:#111;'
                f'padding:0 0 12px 6px">doodle catalogue — sheet {n} of '
                f'{len(sheets)} · {len(batch)} of {len(all_d)} drawings</div>'
                f'{"".join(cells)}</body>')
            path = OUT / f"_catalogue-{n}.png"
            pg.locator("body").screenshot(path=str(path))
            made.append(path)
            print(f"  sheet {n}: {len(batch)} drawings -> {path.name}")
        b.close()

    print(f"\n  {len(all_d)} drawings across {len(made)} sheets")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
