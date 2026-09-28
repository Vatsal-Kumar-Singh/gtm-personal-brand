"""Deterministic gates for a rendered slide. The visual half of the gauntlet.

`lint_draft.py` gates the words. Nothing gated the picture, so every design
defect this session was caught by a human looking at a PNG — the detached
underline survived eleven slides that way. These checks measure the render
instead, in the browser and in the pixels, so the same defect cannot ship twice.

    python tools/design_gates.py content/post-06.yml
    python tools/design_gates.py content/post-04.yml --calibrate

Each check is here because something actually broke:

  paint-outside-box   the underline hung 55px below its own bounding box, so
                      every collision check that trusted getBoundingClientRect
                      said the layout was fine. Measures INK, not boxes.
  collision           heading over body, body over doodle
  overflow            content past the sheet edge
  safe-margin         ink crowding the border
  baseline            text floating between rules instead of sitting on them
  contrast            WCAG AA for every ink colour on paper
  feed-legibility     LinkedIn serves this at ~500px wide; 1080px type lies
  bottom-gap          a slide that stops halfway down the page
  orphan              a paragraph ending in one stranded word
  deck-length         gtm-post §6 wants 8-12, or exactly 1 for a card

Thresholds marked CALIBRATED were set by measuring the twelve slides of post 4
and the post 6 card and taking the observed range, not by picking a round
number. `--calibrate` reprints those measurements so they can be reset when the
template changes.
"""
from __future__ import annotations

import argparse
import io
import json
import pathlib
import sys
from dataclasses import dataclass, asdict

import yaml
from PIL import Image
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import render_diary as R  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent

# --- thresholds ------------------------------------------------------------
PAINT_SLACK = 6        # px of ink allowed outside an element's own box
SAFE_MARGIN = 26       # px of clear paper inside the sheet border
BASELINE_TOL = 10      # px a text line may sit off its rule
CONTRAST_MIN = 4.5     # WCAG AA for body text
FEED_SCALE = 500 / R.W  # LinkedIn's desktop feed width for a 4:5 image
FEED_MIN_PT = 13.0     # px at feed scale below which type stops being read
BOTTOM_GAP_MAX = 250   # CALIBRATED — post 4's slides run 40-196px
INK_MIN, INK_MAX = 0.020, 0.140   # CALIBRATED — post 4 runs 0.031-0.119
ORPHAN_FRAC = 0.14     # a last line under this share of the column is stranded


@dataclass
class Finding:
    slide: int
    check: str
    severity: str
    message: str
    value: str = ""


MEASURE = r"""() => {
  const px = (el) => { const r = el.getBoundingClientRect();
    return {x:r.x, y:r.y, w:r.width, h:r.height,
            top:r.top, bottom:r.bottom, left:r.left, right:r.right}; };
  const lineRects = (el) => {
    const out = [];
    const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = walk.nextNode())) {
      if (!n.nodeValue.trim()) continue;
      const rg = document.createRange();
      rg.selectNodeContents(n);
      for (const r of rg.getClientRects()) {
        if (r.width < 2 || r.height < 2) continue;
        out.push({x:r.x, y:r.y, w:r.width, h:r.height,
                  top:r.top, bottom:r.bottom, right:r.right});
      }
    }
    return out;
  };
  const q = (s) => document.querySelector(s);
  const sheet = q('.sheet') || document.body;
  const boxes = {};
  for (const s of ['.hd','.body','.art','.marg','.label','.series','.t','.strap']) {
    const el = q(s); if (el) boxes[s] = px(el);
  }
  const sizes = [];
  const SKIP = new Set(['STYLE','SCRIPT','TITLE','META','HEAD']);
  document.querySelectorAll('*').forEach(el => {
    if (SKIP.has(el.tagName)) return;
    const hasText = [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim());
    if (hasText) sizes.push({sel: (el.getAttribute('class') || el.tagName).toString(),
                             size: parseFloat(getComputedStyle(el).fontSize)});
  });
  document.querySelectorAll('svg text').forEach(t => {
    sizes.push({sel: 'svg text', size: parseFloat(getComputedStyle(t).fontSize)});
  });
  const rules = q('.rules');
  return {
    kind: q('.sheet') ? 'page' : 'cover',
    sheet: px(sheet),
    boxes: boxes,
    headLines: q('.hd') ? lineRects(q('.hd')) : (q('.t') ? lineRects(q('.t')) : []),
    paras: [...document.querySelectorAll('.body p')].map(p => (
      {rect: px(p), lines: lineRects(p), text: p.textContent})),
    sizes: sizes,
    grid: rules ? parseFloat(getComputedStyle(rules).backgroundSize.split(' ')[1]) : null,
    phase: rules ? parseFloat(getComputedStyle(rules).backgroundPosition.split(' ').pop()) : null,
    phaseRaw: rules ? getComputedStyle(rules).backgroundPosition : null,
    overflowX: sheet.scrollWidth - sheet.clientWidth,
    overflowY: sheet.scrollHeight - sheet.clientHeight,
  };
}"""


# --- pixel helpers ---------------------------------------------------------

def _lum(hex_colour: str) -> float:
    h = hex_colour.lstrip("#")
    out = []
    for i in (0, 2, 4):
        c = int(h[i:i + 2], 16) / 255
        out.append(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * out[0] + 0.7152 * out[1] + 0.0722 * out[2]


def contrast(a: str, b: str) -> float:
    la, lb = _lum(a), _lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def _rgb(hex_colour: str) -> tuple[int, int, int]:
    h = hex_colour.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore


def ink_mask(img: Image.Image, paper: tuple[int, int, int],
             tol: int = 34) -> list[list[bool]]:
    """True where a pixel is WRITING. Not merely 'differs from paper'.

    The first version tested distance-from-paper alone, and the blue ruling
    cleared it by one point (103 against a 102 threshold). The ruling spans the
    full width and the red margin line the full height, so every slide measured
    0px of margin on all four sides and the gate was useless.

    The stationery — ruling and margin line — is printed on the page, not
    written on it. Anything within tol of either is paper as far as layout is
    concerned."""
    px = img.convert("RGB").load()
    w, h = img.size
    stationery = (paper, _rgb(R.RULE), _rgb(R.RED))
    out = []
    for y in range(h):
        row = []
        for x in range(w):
            p = px[x, y]
            row.append(all(abs(p[0] - s[0]) + abs(p[1] - s[1])
                           + abs(p[2] - s[2]) > tol * 3 for s in stationery))
        out.append(row)
    return out


def ink_bbox(mask, x0, y0, x1, y1):
    """Tight box round the ink inside a region, or None."""
    top = left = 10 ** 9
    bottom = right = -1
    for y in range(max(0, y0), min(len(mask), y1)):
        row = mask[y]
        for x in range(max(0, x0), min(len(row), x1)):
            if row[x]:
                top = min(top, y); bottom = max(bottom, y)
                left = min(left, x); right = max(right, x)
    return None if bottom < 0 else (left, top, right, bottom)


# --- the checks ------------------------------------------------------------

def check_slide(i: int, m: dict, img: Image.Image, spec: dict) -> list[Finding]:
    f: list[Finding] = []
    add = lambda c, s, msg, v="": f.append(Finding(i, c, s, msg, str(v)))
    sh = m["sheet"]
    inset = R.BORDER + 2
    mask = ink_mask(img, _rgb(R.PAPER))

    # --- overflow ---------------------------------------------------------
    if m["overflowX"] > 1 or m["overflowY"] > 1:
        add("overflow", "error",
            "content is taller or wider than the sheet and is being clipped",
            f"x+{m['overflowX']} y+{m['overflowY']}")

    for name, b in m["boxes"].items():
        if b["right"] > sh["right"] + 1 or b["bottom"] > sh["bottom"] + 1 \
                or b["left"] < sh["left"] - 1 or b["top"] < sh["top"] - 1:
            add("overflow", "error", f"{name} extends past the sheet", name)

    # --- paint outside the box -------------------------------------------
    # The defect getBoundingClientRect cannot see. An inline border-bottom, a
    # drop-shadow, a descender: all paint outside the measured box, and every
    # box-based check then certifies a layout that visibly collides.
    stack = [n for n in (".hd", ".body", ".art") if n in m["boxes"]]
    for k, name in enumerate(stack):
        b = m["boxes"][name]
        # Scan only as far as the next element's top. A fixed strip below the
        # box caught the NEXT element's text and called every slide broken.
        nxt = m["boxes"][stack[k + 1]]["top"] if k + 1 < len(stack)             else sh["bottom"] - inset
        lo, hi = int(b["bottom"] + PAINT_SLACK), int(nxt)
        if hi - lo < 2:
            continue
        below = ink_bbox(mask, int(b["left"]), lo, int(b["right"]), hi)
        if below:
            # Escaping a box with no visual boundary is only a defect if the
            # ink REACHES something. .art routinely spills out of .col and is
            # still nowhere near the sheet edge.
            sev = "error" if below[3] >= hi - PAINT_SLACK else "warn"
            add("paint-outside-box", sev,
                f"{name} paints ink {int(below[3] - b['bottom'])}px below its "
                f"own box, in the gap before {stack[k + 1] if k + 1 < len(stack) else 'the sheet edge'}"
                f" — box-based layout cannot see this",
                f"{int(below[3] - b['bottom'])}px")

    # --- collision --------------------------------------------------------
    order = [n for n in (".hd", ".body", ".art") if n in m["boxes"]]
    for a, b in zip(order, order[1:]):
        ra, rb = m["boxes"][a], m["boxes"][b]
        if ra["bottom"] > rb["top"] + 2 and ra["right"] > rb["left"] \
                and rb["right"] > ra["left"]:
            add("collision", "error", f"{a} overlaps {b}",
                f"{int(ra['bottom'] - rb['top'])}px")
    marg = m["boxes"].get(".marg")
    if marg:
        for other in order:
            ro = m["boxes"][other]
            if marg["right"] > ro["left"] and ro["right"] > marg["left"] \
                    and marg["bottom"] > ro["top"] and ro["bottom"] > marg["top"]:
                add("collision", "error",
                    f"marginalia overlaps {other} instead of sitting in the gutter")

    # --- safe margin ------------------------------------------------------
    # The sheet's own border IS ink, so measure inside it or every slide
    # reports a 0px margin on all four sides.
    inset = R.BORDER + 2
    bb = ink_bbox(mask, int(sh["left"]) + inset, int(sh["top"]) + inset,
                  int(sh["right"]) - inset, int(sh["bottom"]) - inset)
    if bb:
        gaps = {"left": bb[0] - (sh["left"] + inset),
                "top": bb[1] - (sh["top"] + inset),
                "right": (sh["right"] - inset) - bb[2],
                "bottom": (sh["bottom"] - inset) - bb[3]}
        for side, g in gaps.items():
            if g < SAFE_MARGIN:
                add("safe-margin", "warn",
                    f"ink comes within {int(g)}px of the {side} edge "
                    f"(want {SAFE_MARGIN})", int(g))
        # --- bottom gap ---------------------------------------------------
        if gaps["bottom"] > BOTTOM_GAP_MAX:
            add("bottom-gap", "warn",
                f"{int(gaps['bottom'])}px of empty paper below the last ink — "
                f"the slide stops early", int(gaps["bottom"]))

    # --- ink density ------------------------------------------------------
    x0, y0 = int(sh["left"]) + inset, int(sh["top"]) + inset
    x1, y1 = int(sh["right"]) - inset, int(sh["bottom"]) - inset
    inside = sum(sum(1 for x in range(x0, x1) if mask[y][x])
                 for y in range(y0, y1))
    area = (x1 - x0) * (y1 - y0)
    dens = inside / area
    if dens < INK_MIN:
        add("ink-density", "warn", f"slide is {dens:.1%} ink — thin for a "
            f"1080x1350 card", f"{dens:.3f}")
    elif dens > INK_MAX:
        add("ink-density", "warn", f"slide is {dens:.1%} ink — crowded",
            f"{dens:.3f}")

    # --- baseline ---------------------------------------------------------
    if m["grid"] and m["phase"] is not None:
        for p in m["paras"]:
            for ln in p["lines"]:
                off = (ln["bottom"] - sh["top"] - m["phase"]) % m["grid"]
                off = min(off, m["grid"] - off)
                if off > BASELINE_TOL:
                    add("baseline", "warn",
                        f"a line of body text sits {off:.0f}px off the ruling — "
                        f"it floats between two rules", f"{off:.0f}px")
                    break

    # --- orphan -----------------------------------------------------------
    for p in m["paras"]:
        if len(p["lines"]) < 2:
            continue
        col = max(l["w"] for l in p["lines"])
        last = p["lines"][-1]
        if last["w"] / col < ORPHAN_FRAC:
            add("orphan", "warn",
                f'paragraph ends with a stranded fragment: '
                f'"{p["text"].strip()[-24:]}"', f"{last['w'] / col:.0%}")

    # --- feed legibility --------------------------------------------------
    for s in m["sizes"]:
        at_feed = s["size"] * FEED_SCALE
        if at_feed < FEED_MIN_PT:
            add("feed-legibility", "warn",
                f"{s['sel']} is {s['size']:.0f}px, which is {at_feed:.1f}px in "
                f"the feed — under the {FEED_MIN_PT}px floor",
                f"{at_feed:.1f}px")
            break
    return f


def _lab(hex_colour: str) -> tuple[float, float, float]:
    """sRGB -> CIE L*a*b*, D65. Needed because RGB distance is not perceptual:
    two jackets can be far apart in RGB and still look like the same book."""
    h = hex_colour.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = f(r), f(g), f(b)
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 1.00000
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883
    k = lambda t: t ** (1 / 3) if t > 0.008856 else 7.787 * t + 16 / 116
    fx, fy, fz = k(x), k(y), k(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def delta_e(a: str, b: str) -> float:
    la, lb = _lab(a), _lab(b)
    return sum((p - q) ** 2 for p, q in zip(la, lb)) ** 0.5


# CALIBRATED AGAINST A HUMAN, not chosen. The first floors (28 / 18) passed
# a set whose closest pairs were dE 31 and dE 36, and both were rejected on
# sight. These sit above everything that was rejected, with margin.
DELTA_ADJACENT = 55    # consecutive Acts: obviously different books
DELTA_ANY = 42         # any two Acts: not confusable on a shelf


def check_series() -> list[Finding]:
    """The shelf. A jacket is only meaningful if it is distinguishable from the
    other jackets, and that is a property of the SET, not of any one colour —
    so it cannot be checked while rendering a single post."""
    f: list[Finding] = []
    src = ROOT / "content" / "series.yml"
    if not src.exists():
        return [Finding(0, "series", "error", "content/series.yml is missing")]
    s = yaml.safe_load(src.read_text(encoding="utf-8"))
    acts = s["acts"]
    for n, act in sorted(acts.items()):
        c = contrast(act["colour"], R.PAPER)
        if c < CONTRAST_MIN:
            f.append(Finding(0, "series", "error",
                             f"Act {n} jacket {act['colour']} is {c:.1f}:1 on "
                             f"paper — the cream label stops reading",
                             f"{c:.2f}"))
    ids = sorted(acts)
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            d = delta_e(acts[a]["colour"], acts[b]["colour"])
            adj = (b == a + 1)
            floor = DELTA_ADJACENT if adj else DELTA_ANY
            if d < floor:
                f.append(Finding(0, "series", "error",
                                 f"Acts {a} and {b} are dE {d:.0f} apart"
                                 f"{' and run consecutively' if adj else ''} — "
                                 f"they read as the same book (floor {floor})",
                                 f"{d:.1f}"))
    return f


def check_torn_fit() -> list[Finding]:
    """A torn card is rendered tilted, and a tilted rectangle needs more room
    than a square one. This is pure geometry, so it is checked from the
    constants rather than from a render — which also means it catches a bad
    TORN_TILT or TORN_PAD before anything is rendered at all."""
    import math
    ws, hs = R.W - 2 * R.TORN_PAD, R.H - 2 * R.TORN_PAD
    a = abs(math.radians(R.TORN_TILT))
    bw = ws * math.cos(a) + hs * math.sin(a)
    bh = ws * math.sin(a) + hs * math.cos(a)
    out = []
    for name, need, have in (("width", bw, R.W), ("height", bh, R.H)):
        slack = (have - need) / 2
        if slack < 18:
            out.append(Finding(0, "torn-fit", "error",
                               f"tilted {R.TORN_TILT} deg, the sheet needs "
                               f"{need:.0f}px of {name} in a {have}px canvas — "
                               f"{slack:.0f}px of margin, want 18",
                               f"{slack:.0f}px"))
    return out


def check_deck(spec: dict, measures: list[dict]) -> list[Finding]:
    f: list[Finding] = []
    n = len(measures)
    if n != 1 and not 8 <= n <= 12:
        f.append(Finding(0, "deck-length", "error",
                         f"gtm-post §6 wants 8-12 slides or exactly 1 card; "
                         f"this deck has {n}", str(n)))
    for name, colour in (("ink", R.INK), ("accent", R.ACCENT)):
        c = contrast(colour, R.PAPER)
        if c < CONTRAST_MIN:
            f.append(Finding(0, "contrast", "error",
                             f"{name} {colour} on paper is {c:.1f}:1, under "
                             f"WCAG AA {CONTRAST_MIN}:1", f"{c:.2f}"))
    return f


# --- driver ----------------------------------------------------------------

def run(spec_path: pathlib.Path) -> tuple[list[Finding], list[dict]]:
    spec = yaml.safe_load(spec_path.read_text(encoding="utf-8"))
    fb = R.b64(R.FONT)
    findings: list[Finding] = []
    measures: list[dict] = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": R.W, "height": R.H},
                        device_scale_factor=1)
        for i, html in enumerate(R.build(fb, spec), 1):
            pg.set_content(html, wait_until="load")
            pg.evaluate("document.fonts.ready")
            # A torn single card is rendered tilted. Measure it flat: rotation
            # makes getBoundingClientRect return the axis-aligned box of a
            # rotated element, which would report false collisions, false
            # margins and false baselines for a transform that cannot move
            # anything relative to anything else inside the sheet. `!important`
            # in a stylesheet beats the inline style the layout script sets.
            pg.add_style_tag(content=".wrap{transform:none !important}")
            m = pg.evaluate(MEASURE)
            shot = pg.screenshot(clip={"x": 0, "y": 0, "width": R.W,
                                       "height": R.H})
            img = Image.open(io.BytesIO(shot))
            measures.append(m)
            if m["kind"] == "page":
                findings += check_slide(i, m, img, spec)
        b.close()
    findings += check_deck(spec, measures)
    findings += check_series()
    if len(measures) == 1 and measures[0]["kind"] == "page":
        findings += check_torn_fit()
    if "act" not in spec:
        findings.append(Finding(0, "act", "error",
            "spec does not declare `act:`, so its jacket colour is not "
            "tied to the calendar — see content/series.yml"))
    return findings, measures


def calibration(measures: list[dict], spec_path: pathlib.Path) -> str:
    out = [f"CALIBRATION — {spec_path.name}", ""]
    for i, m in enumerate(measures, 1):
        if m["kind"] != "page":
            out.append(f"  slide {i:02d}  cover")
            continue
        sizes = sorted({round(s["size"]) for s in m["sizes"]})
        out.append(f"  slide {i:02d}  paras={len(m['paras'])}  "
                   f"grid={m['grid']}  phase={m['phase']}  sizes={sizes}")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)

    src = pathlib.Path(a.spec)
    if not src.is_absolute():
        src = ROOT / a.spec
    if not src.exists():
        print(f"no such spec: {src}", file=sys.stderr)
        return 1

    findings, measures = run(src)
    if a.json:
        print(json.dumps([asdict(f) for f in findings], indent=2))
        return 0
    if a.calibrate:
        print(calibration(measures, src))
        print()

    err = [f for f in findings if f.severity == "error"]
    for f in findings:
        tag = "ERROR" if f.severity == "error" else "warn "
        print(f"  {tag} slide {f.slide:02d}  [{f.check}] {f.message}")
    if not findings:
        print(f"  clean: {src.name} — {len(measures)} slide(s), no findings")
    else:
        print(f"\n  {len(err)} error(s), {len(findings) - len(err)} warning(s)")
    return 1 if err else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
