"""Tile a rendered deck into one image, for reviewing the whole thing at once.

    python tools/contact_sheet.py out/post04
"""
from __future__ import annotations

import pathlib
import sys

from PIL import Image, ImageDraw

COLS = 4
THUMB_W = 340
GAP = 18
PAD = 26
BG = (233, 207, 196)      # the series wash, so the sheet matches the deck
LABEL = (60, 40, 34)


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 1
    src = pathlib.Path(argv[0])
    if not src.is_absolute():
        src = pathlib.Path(__file__).resolve().parent.parent / argv[0]
    slides = sorted(src.glob("slide-*.png"))
    if not slides:
        print(f"no slides in {src}", file=sys.stderr)
        return 1

    first = Image.open(slides[0])
    ratio = first.height / first.width
    tw, th = THUMB_W, int(THUMB_W * ratio)
    rows = (len(slides) + COLS - 1) // COLS
    W = PAD * 2 + COLS * tw + (COLS - 1) * GAP
    H = PAD * 2 + rows * (th + 26) + (rows - 1) * GAP

    sheet = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(sheet)
    for i, p in enumerate(slides):
        c, r = i % COLS, i // COLS
        x = PAD + c * (tw + GAP)
        y = PAD + r * (th + 26 + GAP)
        im = Image.open(p).convert("RGB").resize((tw, th), Image.LANCZOS)
        sheet.paste(im, (x, y))
        draw.rectangle([x, y, x + tw - 1, y + th - 1], outline=(17, 17, 17), width=2)
        draw.text((x + 4, y + th + 6), p.stem.replace("slide-", "slide "),
                  fill=LABEL)

    out = src / "contact-sheet.png"
    sheet.save(out)
    print(f"  {out}  {len(slides)} slides  {sheet.width}x{sheet.height}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
