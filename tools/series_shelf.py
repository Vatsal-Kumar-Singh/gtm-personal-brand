"""Render the six Act jackets side by side — the shelf.

    python tools/series_shelf.py
    python tools/series_shelf.py --open

The colour system only works if the six read as ONE series. That is not
checkable a jacket at a time, and it was not checkable at all until this
existed: post 4 and post 6 were picked independently and happened to clash.

Reuses render_diary's own cover() so what appears here is what ships, not a
mock-up of it.
"""
from __future__ import annotations

import pathlib
import subprocess
import sys

import yaml
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import render_diary as R  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

# One doodle per Act, chosen for what the Act is about rather than at random —
# a shelf of six identical drawings would not show whether the jackets work
# with different amounts of ink on them.
ART = {
    1: ("person_shrug", "no_column_for_nothing"),
    2: ("graph_flat", "graph_up"),
    3: ("filing_public", "funnel_numbered"),
    4: ("scale", "ask_the_box"),
    5: ("docs", "cross_out"),
    6: ("person_point", "star"),
}


def main(argv: list[str]) -> int:
    s = yaml.safe_load((ROOT / "content" / "series.yml").read_text("utf-8"))
    fb = R.b64(R.FONT)
    out = ROOT / "out" / "series"
    out.mkdir(parents=True, exist_ok=True)

    tiles = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": R.W, "height": R.H},
                        device_scale_factor=1)
        for n in sorted(s["acts"]):
            act = s["acts"][n]
            wk = act["weeks"]
            span = f"Weeks {wk[0]}–{wk[-1]}" if len(wk) > 1 else f"Week {wk[0]}"
            words = act["title"].split()
            mid = (len(words) + 1) // 2
            title = ([" ".join(words)] if len(words) <= 3
                     else [" ".join(words[:mid]), " ".join(words[mid:])])
            slide = {"kind": "cover", "title": title, "strap": span,
                     "doodles": list(ART[n]), "widths": [190, 190]}
            series = {"colour": act["colour"],
                      "wash": R.mix(act["colour"], R.PAPER, 0.24),
                      "name": s["name"]}
            pg.set_content(R.cover(fb, slide, series), wait_until="load")
            pg.evaluate("document.fonts.ready")
            f = out / f"act-{n}.png"
            pg.screenshot(path=str(f), clip={"x": 0, "y": 0,
                                             "width": R.W, "height": R.H})
            tiles.append(f)
            print(f"  act {n}  {act['colour']}  {act['title']}")
        b.close()

    # Two rows of three, on a neutral board so no single jacket is flattered
    # by the background.
    tw, th = 540, 675
    pad, board = 26, (232, 230, 222)
    sheet = Image.new("RGB", (tw * 3 + pad * 4, th * 2 + pad * 3), board)
    for i, f in enumerate(tiles):
        im = Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS)
        x = pad + (i % 3) * (tw + pad)
        y = pad + (i // 3) * (th + pad)
        sheet.paste(im, (x, y))
    dest = out / "shelf.png"
    sheet.save(dest)
    print(f"\n  {dest.relative_to(ROOT)}  {sheet.size[0]}x{sheet.size[1]}")
    if "--open" in argv:
        subprocess.run(["explorer", str(out).replace("/", "\\")], check=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
