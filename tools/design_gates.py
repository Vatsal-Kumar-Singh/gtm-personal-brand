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


STOP = set("a an the and or but of to in on for with is are was were it its this "
           "that these those you your they them their we our not no as at by be "
           "if so what who when where why how one two three same different each "
           "does do did has have had from into out up down over under "
           "already thing things every just very some many other more most "
           "still even also been being will would could should than then "
           "there here about after before because which while must cannot "
           "goes make made take look see know want need get got say says".split())


def _words(s: str) -> set[str]:
    import re as _re
    s = _re.sub(r"<[^>]+>", " ", s or "")
    return {w for w in _re.findall(r"[a-z]{3,}", s.lower())} - STOP


def rank_doodles(copy: set[str], k: int = 3) -> list[tuple[int, str]]:
    """Score every doodle in the catalogue against one slide's copy.

    The content is the narrative; the drawing is a visual helper. So the choice
    is not "which drawing do I like" — it is "which of the 108 actually has
    anything to do with what this slide says". Weighted: what it depicts counts
    most, its name next, its tags least.

    A top score of zero is a real answer, not a failure: the catalogue may hold
    nothing lexically near a metaphorical slide. The gate handles that case by
    falling back to requiring a written bridge, rather than forcing a bad pick.
    """
    import doodles as _d
    out = []
    for d in _d.all_doodles():
        s = (3 * len(_words(d.depicts) & copy)
             + 2 * len(_words(d.name.replace("_", " ")) & copy)
             + 1 * len(set(d.tags) & copy))
        if s:
            out.append((s, d.name))
    return sorted(out, reverse=True)[:k]


def slide_copy(s: dict) -> set[str]:
    return _words(" ".join(str(x) for x in (
        [s.get("heading", ""), s.get("strap", "")]
        + list(s.get("title", [])) + list(s.get("lines", []))
        + [r.get(k2, "") for r in s.get("rows", []) for k2 in ("left", "right")]
        + list(s.get("columns", []))
        + [v for side in ("left", "right") if isinstance(s.get(side), dict)
           for v in [s[side].get("label", "")] + list(s[side].get("lines", []))]
    )))


def _drawn_numbers(name: str) -> list[str]:
    """Figures a drawing writes on itself. Five in the catalogue do."""
    import re as _re
    import doodles as _d
    try:
        svg = _d.get(name)(400)
    except Exception:
        return []
    out = []
    for t in _re.findall(r">([^<>]*)</text>", svg):
        out += _re.findall(r"[\d][\d,.]*%?", t)
    return out


def check_drawn_numbers(spec: dict) -> list[Finding]:
    """A drawing that writes a number is asserting that number on the card.

    `funnel_numbered` renders 1,143 / 764 / 475 / 41% — post 4's figures, baked
    in. Dropped onto post 8's slide about a 44/56 split it put four unrelated
    and unregistered numbers on a public card, under copy that says something
    else. `receipt_free` renders "$2,000" and went onto a slide whose own line
    is "stated without anyone saying a number".

    Neither is catchable by the fit ranking, which scores words. So: if a
    drawing writes figures and NONE of them appear in the slide's copy, the
    card is publishing numbers the post never claimed — an error. If some
    match, it is a deliberate pairing (post 4's `tier_bins` writes 625 and 1574
    under a line about their 2,199 total) and only worth a warning.

    This is also a claim-register hole, not just a design one: a number baked
    into a drawing never passed `internal/claim-register.md` on its way to the
    slide.
    """
    import re as _re

    def norm(t: str) -> str:
        """2,000 / $2,000 / 2000. / 41% / 20,000+ all compare equal to 2000 etc.

        The first version kept the trailing full stop, so a slide reading
        "near $855 to $2,000." did not match a drawing writing "$2,000" and the
        gate reported post 4 as broken when it was not.
        """
        return t.replace(",", "").lstrip("$").rstrip(".%+")

    # Scoped to the WHOLE deck, not the one slide. `receipt_free` writes
    # 2,000 -> 0 on post 4's last slide, and 2,000 is the market price that
    # deck establishes six slides earlier; that is a carried figure, not an
    # invented one. A number the post never states anywhere is the real fault.
    allcopy = " ".join(
        str(v) for sl in spec.get("slides", [])
        for v in ([sl.get("heading", ""), sl.get("strap", "")]
                  + list(sl.get("lines") or []) + list(sl.get("title") or [])))
    digits = {norm(x) for x in _re.findall(r"[\d][\d,.]*%?\+?", allcopy)}

    out: list[Finding] = []
    for i, s in enumerate(spec.get("slides", []), 1):
        names = ([s["doodle"]] if s.get("doodle") else list(s.get("doodles", [])))
        for side in ("left", "right"):
            if isinstance(s.get(side), dict) and s[side].get("doodle"):
                names.append(s[side]["doodle"])
        if not names:
            continue
        for n in names:
            drawn = _drawn_numbers(n)
            if not drawn:
                continue
            hit = [d for d in drawn if norm(d) in digits]
            if not hit:
                out.append(Finding(i, "drawn-numbers", "error",
                                   f"'{n}' writes {drawn} on the card, and not "
                                   f"one of those figures appears in the "
                                   f"slide's copy. The drawing is publishing "
                                   f"numbers this post never claimed, and a "
                                   f"number baked into a drawing never passed "
                                   f"the claim register."))
            elif len(hit) < len(drawn):
                out.append(Finding(i, "drawn-numbers", "warn",
                                   f"'{n}' writes {drawn}; only {hit} appear in "
                                   f"the copy. Deliberate pairings are fine — "
                                   f"check the rest are meant to be read."))
    return out


def check_doodle_fit(spec: dict) -> list[Finding]:
    """A drawing has to be about the slide it is on.

    Post 7 shipped `price_tag` — "The data exists. Somebody already sells it." —
    on a slide about what lead-gen copy assumes, and `envelope` ("A cold email")
    on the cover of a post about ads. Both rendered fine and passed every
    geometric check.

    The rule: the content is the narrative, the drawing is a helper. So the
    choice is constrained to the top 3 of a ranking over the WHOLE catalogue,
    scored against this slide's copy. Picking outside the top 3 is allowed —
    lexical overlap is a proxy and a good metaphor often has none — but only
    with a `why:` that BRIDGES the two, naming a word from the doodle's own
    depicts and a word from the slide. "It looks good" cannot pass that. An
    override is reported as a warning so it stays visible rather than silent.
    """
    import doodles as _d
    out: list[Finding] = []
    for i, s in enumerate(spec.get("slides", []), 1):
        names = ([s["doodle"]] if s.get("doodle") else list(s.get("doodles", [])))
        if isinstance(s.get("margin"), dict) and s["margin"].get("doodle"):
            names.append(s["margin"]["doodle"])
        for side in ("left", "right"):
            if isinstance(s.get(side), dict) and s[side].get("doodle"):
                names.append(s[side]["doodle"])
        if not names:
            continue

        copy = slide_copy(s)
        top = rank_doodles(copy, 3)
        best = [n for _, n in top]
        why = str(s.get("why", "")).strip()
        ww = _words(why)

        for n in names:
            try:
                d = _d.get(n)
            except KeyError:
                out.append(Finding(i, "doodle-fit", "error", f"no doodle named {n!r}"))
                continue
            if "marginalia" in d.tags:
                continue          # a gutter mark annotates the page, it does
                                  # not illustrate it; nothing to rank it against
            dep = _words(d.depicts + " " + n.replace("_", " "))

            # a bridging note, judged on its own merits
            bridged = bool(why) and len(why) >= 40 and (ww & dep) and (ww & copy)

            if not bridged:
                if not why:
                    msg = (f"{n!r} has no `why:`. Every drawing is a claim about "
                           f"the slide, so every drawing states its reason. "
                           f"this slide. Catalogue ranks: "
                           f"{', '.join(f'{m} ({sc})' for sc, m in top) or '(nothing scores)'}. "
                           f"Pick one, or add a `why:` bridging both sides. "
                           f"It depicts \"{d.depicts}\"")
                elif len(why) < 40:
                    msg = f"`why:` is {len(why)} chars. Explain the link, do not label it."
                elif not (ww & dep):
                    msg = (f"`why:` never mentions what {n!r} depicts "
                           f"(\"{d.depicts}\"). Bridge both sides.")
                else:
                    msg = "`why:` never mentions anything on the slide. Bridge both sides."
                out.append(Finding(i, "doodle-fit", "error", msg))
            elif top and n not in best:
                out.append(Finding(i, "doodle-fit", "warn",
                    f"{n!r} was chosen over the ranked best ({best[0]}); the "
                    f"reason is recorded on the slide."))
    return out


def check_treatments(spec: dict) -> list[Finding]:
    """Options had to be offered before the artwork was built.

    Post 4's cover was rejected three times, three full render cycles, because
    finished work was presented instead of concepts. The habit of offering 3-4
    visual treatments first was agreed, then lived only in an agent definition,
    which is a recommendation. A spec now records the treatments that were put
    up and which one was picked, or it does not ship.
    """
    if spec.get("treatments_waived"):
        if len(str(spec["treatments_waived"])) < 30:
            return [Finding(0, "treatments", "error",
                            "`treatments_waived:` needs a reason, not a flag.")]
        return []
    tr = spec.get("treatments")
    if not isinstance(tr, list) or len(tr) < 3:
        return [Finding(0, "treatments", "error",
                        "the spec records fewer than 3 design treatments. List "
                        "the options that were offered under `treatments:` and "
                        "name the pick under `chosen:`. Building before "
                        "offering is how post 4's cover was rejected three "
                        "times.")]
    chosen = spec.get("chosen")
    if not chosen:
        return [Finding(0, "treatments", "error",
                        "`treatments:` are recorded but no `chosen:`. Say which "
                        "one he picked.")]
    # Split on the em dash only. Splitting on "-" too turned "Red-line split"
    # into "red" and refused a pick that was on the list.
    labels = [str(x).split("—")[0].strip().lower() for x in tr]
    if str(chosen).strip().lower() not in labels:
        return [Finding(0, "treatments", "error",
                        f"`chosen: {chosen}` is not one of the treatments "
                        f"offered ({', '.join(labels)}).")]
    return []


def check_deck(spec: dict, measures: list[dict]) -> list[Finding]:
    f: list[Finding] = []
    n = len(measures)
    # `length_waived:` is the same escape `treatments_waived:` uses, and for
    # the same reason: the spec is a default, not a law, but departing from it
    # has to be a recorded decision rather than a quiet one. Post 10 is six
    # slides because the blind men are three accounts and padding to eleven
    # would mean inventing beats the fable does not have — that is a good
    # reason, and it is written down where the next person will find it.
    waiver = str(spec.get("length_waived", "") or "")
    if n != 1 and not 8 <= n <= 12 and not waiver:
        f.append(Finding(0, "deck-length", "error",
                         f"gtm-post §6 wants 8-12 slides or exactly 1 card; "
                         f"this deck has {n}. Add `length_waived:` with a "
                         f"reason if that is deliberate.", str(n)))
    elif waiver and len(waiver) < 30:
        f.append(Finding(0, "deck-length", "error",
                         "`length_waived:` needs a reason, not a flag."))
    elif waiver and 8 <= n <= 12:
        f.append(Finding(0, "deck-length", "warn",
                         f"`length_waived:` is set but this deck is {n} slides, "
                         f"which is inside the spec. Drop the waiver."))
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
    findings += check_treatments(spec)
    findings += check_doodle_fit(spec)
    findings += check_drawn_numbers(spec)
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


def explain(spec_path: pathlib.Path) -> str:
    """Print, per slide, why each drawing is on it — and the judge's layman
    verdict if one has been recorded.

    Vatsal asked to be TOLD the reasoning and whether a layman would read it the
    way it is meant. Storing the `why:` in a spec and gating on its presence
    satisfies the gate and not the request; this is the part that answers him.
    """
    import yaml as _y
    import doodles as _d
    spec = _y.safe_load(spec_path.read_text(encoding="utf-8"))
    post = spec["post"]
    folder = (f"post{post:02d}" if spec_path.stem == f"post-{post:02d}"
              else spec_path.stem)
    jd = ROOT / "out" / "gauntlet" / "judge" / spec_path.stem
    out = [f"WHY EACH DRAWING IS ON ITS SLIDE — {spec_path.name}", ""]
    for i, s in enumerate(spec["slides"], 1):
        names = ([s["doodle"]] if s.get("doodle") else list(s.get("doodles", [])))
        if not names:
            continue
        head = (s.get("heading") or " / ".join(s.get("title", []))
                ).replace("<br>", " ").replace("<u>", "").replace("</u>", "")
        out.append(f"  slide {i:02d} · {s['kind']} · {head}")
        for n in names:
            try:
                out.append(f"    drawing : {n} — {_d.get(n).depicts}")
            except KeyError:
                out.append(f"    drawing : {n} — MISSING FROM CATALOGUE")
        why = " ".join(str(s.get("why", "(none recorded)")).split())
        out.append(f"    because : {why}")
        # the layman verdict, if a judge has ruled on this exact slide
        verdict = "not yet judged"
        for f in sorted(jd.glob(f"slide-{i:02d}-*.json")) if jd.exists() else []:
            import json as _j
            v = _j.loads(f.read_text(encoding="utf-8"))
            c2 = v.get("C2", {})
            verdict = ("a layman reads it as intended"
                       if c2.get("pass") else
                       f"FAILS the layman read — {c2.get('note', '')[:160]}")
        out.append(f"    layman  : {verdict}")
        out.append("")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--why", action="store_true",
                    help="say why each drawing is on its slide, and "
                         "whether a layman reads it that way")
    ap.add_argument("--rank", action="store_true",
                    help="print the catalogue ranking per slide")
    a = ap.parse_args(argv)

    src = pathlib.Path(a.spec)
    if not src.is_absolute():
        src = ROOT / a.spec
    if not src.exists():
        print(f"no such spec: {src}", file=sys.stderr)
        return 1

    if a.why:
        print(explain(src))
        return 0

    if a.rank:
        spec = yaml.safe_load(src.read_text(encoding="utf-8"))
        for i, s in enumerate(spec["slides"], 1):
            names = ([s["doodle"]] if s.get("doodle") else list(s.get("doodles", [])))
            top = rank_doodles(slide_copy(s), 5)
            print(f"  slide {i:02d}  picked: {', '.join(names) or '(none)'}")
            print(f"            top 5: "
                  + (", ".join(f"{n} ({sc})" for sc, n in top) or "(nothing scores)"))
        return 0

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
