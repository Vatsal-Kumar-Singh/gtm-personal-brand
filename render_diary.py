"""The diary template — Wimpy Kid book covers for the bookends, ruled diary
pages with doodles in between.

    python render_diary.py                 # renders content/post-04.yml
    python render_diary.py content/post-05.yml
    python render_diary.py --open

This file is the engine only. It holds no copy and no drawings:

  * copy lives in `content/*.yml`, where `tools/lint_draft.py` gates it
  * drawings live in the `doodles/` catalogue, browsable via
    `python render_doodle_sheet.py`

Two slide kinds:

  cover   the book jacket. Flat series colour, black rule border, a cream label
          panel knocked slightly askew, title in the hand font, a doodle. Used
          for the first and last slide so a deck opens and shuts like a book.

  page    the ruled page: #faf8eb paper, black border with a hard offset
          shadow, blue rules, red margin line, and text locked to the rule
          spacing so it sits ON the lines rather than floating between them.

Geometry: the CSS spec came as 800x800. This renders 1080x1350 (4:5) because
that is the platform spec in kb/08, it is the taller slot in the feed, and a
diary page is portrait. Spec values are scaled by 1.35; proportions unchanged.
"""
from __future__ import annotations

import base64
import pathlib
import random
import subprocess
import sys

import yaml
from PIL import Image
from playwright.sync_api import sync_playwright

import doodles

ROOT = pathlib.Path(__file__).resolve().parent
FONT = ROOT / "assets" / "fonts" / "DiaryOfAWimpyKidFontRegular.ttf"
SERIES = ROOT / "content" / "series.yml"

W, H = 1080, 1350

# --- the spec, scaled 800 -> 1080 wide (x1.35) -----------------------------
PAD = 54            # 40
BORDER = 7          # 5
SHADOW = 16         # 12
GRID = 64           # 44  (rounded for clean division)
MARGIN_X = 122      # 90  (the red line)
TEXT_X = 168        # 80 past the red line
BODY = 44           # 1.7rem, scaled and nudged up for phone legibility

PAPER = "#faf8eb"
INK = "#111111"
RULE = "#bcd4e6"
RED = "#ff9999"
ACCENT = "#b23a22"

BASE = """
*{{margin:0;padding:0;box-sizing:border-box}}
@font-face{{font-family:'Hand';src:url(data:font/ttf;base64,{fb}) format('truetype');
 font-display:block}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{font-family:'Hand',ui-sans-serif,system-ui,sans-serif;color:{INK};
 -webkit-font-smoothing:antialiased}}
"""


def b64(p: pathlib.Path) -> str:
    return base64.b64encode(p.read_bytes()).decode()


def shade(hex_colour: str, factor: float) -> str:
    """Darken (<1) or lighten (>1) a hex colour. Used for the spine."""
    h = hex_colour.lstrip("#")
    rgb = [int(h[i:i + 2], 16) for i in (0, 2, 4)]
    out = [max(0, min(255, round(c * factor))) for c in rgb]
    return "#" + "".join(f"{c:02x}" for c in out)


def mix(a: str, b: str, t: float) -> str:
    """t of a, (1-t) of b."""
    ha, hb = a.lstrip("#"), b.lstrip("#")
    out = [round(int(ha[i:i + 2], 16) * t + int(hb[i:i + 2], 16) * (1 - t))
           for i in (0, 2, 4)]
    return "#" + "".join(f"{c:02x}" for c in out)


def series_for(spec: dict) -> dict:
    """Resolve the jacket from the post's Act.

    A post says `act: 3` and nothing else about colour. Jacket, spine and page
    wash all derive from that, so a spec cannot claim a colour that contradicts
    where it sits in kb/08's running order — the colour is not a decision the
    post gets to make. `series:` is the legacy escape hatch and warns."""
    if "series" in spec:
        print("  WARNING: this spec hardcodes `series:`. Colour should come "
              "from `act:` so it cannot drift from the calendar.",
              file=sys.stderr)
        return spec["series"]
    if "act" not in spec:
        raise SystemExit("spec declares neither `act:` nor `series:` — see "
                         "content/series.yml")
    s = yaml.safe_load(SERIES.read_text(encoding="utf-8"))
    act = s["acts"].get(spec["act"])
    if not act:
        raise SystemExit(f"no Act {spec['act']} in content/series.yml "
                         f"(the calendar has {len(s['acts'])})")
    return {"colour": act["colour"],
            # The page wash is the jacket knocked back into the paper, so a
            # ruled page still reads as belonging to its book.
            "wash": mix(act["colour"], PAPER, 0.24),
            "name": s["name"], "act": spec["act"], "act_title": act["title"]}


def cover(fb: str, s: dict, series: dict) -> str:
    lines = "".join(f"<span>{l}</span>" for l in s["title"])
    widths = s.get("widths") or [None] * len(s["doodles"])
    art = "".join(doodles.get(n)(w) for n, w in zip(s["doodles"], widths))
    return f"""<!doctype html><meta charset="utf-8"><style>
{BASE.format(fb=fb, W=W, H=H, INK=INK)}
body{{background:{series['colour']};display:flex;align-items:center;
 justify-content:center}}
/* Print texture — a fine dot screen at low opacity reads as stock rather than
   as a flat digital fill. */
.tex{{position:absolute;inset:0;opacity:.10;pointer-events:none;
 background-image:radial-gradient(rgba(0,0,0,.65) 1px,transparent 1px);
 background-size:7px 7px}}
/* The spine wrapping round the left edge — the strongest single cue that this
   is a book jacket and not a poster. */
.spine{{position:absolute;left:0;top:0;bottom:0;width:62px;
 background:{shade(series['colour'], 0.74)};
 border-right:5px solid {INK}}}
/* binding: two head/tail bands across the full spine, plus a stitch line */
.spine b{{position:absolute;left:0;right:0;height:9px;
 background:rgba(0,0,0,.34);box-shadow:0 12px 0 rgba(0,0,0,.18)}}
.spine i{{position:absolute;top:34px;bottom:34px;left:29px;width:3px;
 background:repeating-linear-gradient(rgba(0,0,0,.34) 0 13px,
 transparent 13px 26px)}}
.frame{{position:absolute;top:26px;right:26px;bottom:26px;left:88px;
 border:5px solid {INK};border-radius:4px;opacity:.85}}
.series{{position:absolute;top:52px;left:112px;right:50px;background:{PAPER};
 border:5px solid {INK};border-radius:7px;padding:12px 0 14px;text-align:center;
 font-size:44px;line-height:1;letter-spacing:.11em;color:{INK};
 box-shadow:9px 9px 0 rgba(0,0,0,.38)}}
.stack{{position:absolute;top:186px;left:88px;right:26px;bottom:60px;
 display:flex;flex-direction:column;align-items:center;justify-content:center;
 gap:40px}}
.label{{width:800px;background:{PAPER};border:7px solid {INK};border-radius:8px;
 box-shadow:{SHADOW}px {SHADOW}px 0 rgba(0,0,0,.5);transform:rotate(-1.4deg);
 padding:52px 46px 44px;text-align:center}}
.t{{display:flex;flex-direction:column;gap:2px}}
.t span{{font-size:104px;line-height:1.02;letter-spacing:-.005em}}
.rule{{width:180px;height:5px;background:{INK};margin:28px auto 22px;
 border-radius:3px;opacity:.75}}
.strap{{font-size:40px;line-height:1.3;opacity:.9}}
.art{{display:flex;align-items:flex-end;justify-content:center;gap:48px}}
.art svg{{filter:drop-shadow(0 3px 0 rgba(0,0,0,.22))}}
</style><body>
<div class="tex"></div>
<div class="spine"><b style="top:104px"></b><b style="bottom:104px"></b><i></i></div>
<div class="frame"></div>
<div class="series">{series['name']}</div>
<div class="stack">
  <div class="label">
    <div class="t">{lines}</div>
    <div class="rule"></div>
    <div class="strap">{s['strap']}</div>
  </div>
  <div class="art">{art}</div>
</div>
</body>"""


def tear_edge(h: int, depth: int = 24, seed: int = 6) -> list[tuple[float, float]]:
    """A ragged left edge for a page torn out of the book.

    A random walk, not independent samples per row: torn paper wanders, it does
    not jitter. Seeded, so a re-render reproduces the same tear — a drawing that
    changes on every build is not a drawing, it is noise, and it would make the
    design gates unrepeatable."""
    rnd = random.Random(seed)
    pts: list[tuple[float, float]] = []
    x, y = depth * 0.5, 0.0
    while y < h:
        x = max(0.0, min(depth, x + rnd.uniform(-8, 8)))
        if rnd.random() < 0.10:                    # the occasional deep bite
            x = min(depth, x + rnd.uniform(7, 15))
        pts.append((round(x, 1), round(y, 1)))
        y += 24 * rnd.uniform(0.5, 1.6)
    pts.append((round(x, 1), float(h)))
    return pts


# A single card is a page torn out of the book, not a one-slide deck: ragged
# binding edge, tape holding it back in, and sitting slightly askew. The sheet
# is smaller than a deck page so the rotation has room inside 1080x1350.
TORN_PAD = 76
TORN_TILT = -2.4          # degrees
TEAR_DEPTH = 24

TORN_CSS = """
/* The tilt is applied by the layout script AFTER it has measured, and
   tools/design_gates.py overrides it back to none before measuring its own.
   A rotation makes getBoundingClientRect return the axis-aligned box of the
   rotated element, which would break the baseline, collision and margin gates
   for a purely presentational transform that cannot move anything relative to
   anything else inside the sheet. */
.wrap{position:relative;width:%(WS)spx;height:%(HS)spx;transition:none}
.sheet{clip-path:polygon(%(POLY)s);border-left:none;box-shadow:none;
 filter:drop-shadow(9px 13px 15px rgba(40,26,14,.44))}
/* The crease of a page that was folded to be carried around. Shadow above the
   fold, highlight below it — a flat grey line reads as a scratch, not a fold. */
.fold{position:absolute;left:0;right:0;top:50%%;height:16px;z-index:3;
 pointer-events:none;background:linear-gradient(to bottom,
 rgba(92,72,40,0) 0%%,rgba(92,72,40,.09) 40%%,rgba(92,72,40,.15) 50%%,
 rgba(255,255,255,.30) 60%%,rgba(255,255,255,0) 100%%)}
/* Tape straddles the tear: half on the page, half on the board behind it, which
   is what makes it read as reattached rather than as a decorative strip. */
.tape{position:absolute;width:212px;height:58px;z-index:6;
 background:rgba(228,215,176,.60);
 box-shadow:0 3px 7px rgba(0,0,0,.22),inset 0 0 0 1px rgba(255,255,255,.35);
 clip-path:polygon(4%% 0,96%% 0,100%% 17%%,95%% 37%%,100%% 61%%,96%% 81%%,
 93%% 100%%,7%% 100%%,2%% 79%%,7%% 59%%,1%% 39%%,5%% 19%%)}
.t1{top:168px;left:-46px;transform:rotate(-6.5deg)}
.t2{bottom:214px;left:-40px;transform:rotate(4.5deg)}
"""




_PHOTO_CACHE: dict[str, str] = {}


def _photo_b64(rel: str) -> str:
    """Photographs are embedded, not linked: `set_content` gives the page no
    base URL, so a relative src silently renders as a broken image box."""
    if rel not in _PHOTO_CACHE:
        p = ROOT / rel
        if not p.exists():
            raise SystemExit(f"no such photo: {rel}")
        kind = "jpeg" if p.suffix.lower() in (".jpg", ".jpeg") else "png"
        _PHOTO_CACHE[rel] = f"data:image/{kind};base64,{b64(p)}"
    return _PHOTO_CACHE[rel]


def _photo(d: dict) -> str:
    """A print with tape across two corners. The tilt is per-photo so a deck
    with several does not look like a grid of them."""
    src = _photo_b64(d["src"])
    w = d.get("width", 300)
    tilt = d.get("tilt", -2.4)
    cap = f'<div class="pcap">{d["caption"]}</div>' if d.get("caption") else ""
    return (f'<div class="photo" style="transform:rotate({tilt}deg)">'
            f'<img src="{src}" style="width:{w}px">{cap}'
            f'<i class="tp a"></i><i class="tp b"></i></div>')


def _side(d: dict) -> str:
    """One half of a split page."""
    lines = "".join(f"<p>{x}</p>" for x in d.get("lines", []))
    art = ""
    if d.get("photo"):
        art = f'<div class="sart">{_photo(d["photo"])}</div>'
    elif d.get("doodle"):
        art = (f'<div class="sart">'
               f'{doodles.get(d["doodle"])(d.get("width", 210))}</div>')
    label = f'<div class="slab">{d["label"]}</div>' if d.get("label") else ""
    return f"{label}{lines}{art}"


def _split_body(s: dict) -> str:
    return (f'<div class="sp"><div class="half l">{_side(s["left"])}</div>'
            f'<div class="half r">{_side(s["right"])}</div></div>')


def _ledger_body(s: dict) -> str:
    """Two labelled columns of rows. A row marked `differs` is the point of the
    slide, so it is the one thing in accent."""
    head = (f'<div class="lrow lhead"><p>{s["columns"][0]}</p>'
            f'<p>{s["columns"][1]}</p></div>')
    rows = "".join(
        f'<div class="lrow{" diff" if r.get("differs") else ""}">'
        f'<p>{r["left"]}</p><p>{r["right"]}</p></div>'
        for r in s["rows"])
    photo = f'<div class="lphoto">{_photo(s["photo"])}</div>' if s.get("photo") else ""
    return photo + head + rows


def page(fb: str, s: dict, series: dict, torn: bool = False) -> str:
    kind = s.get("kind", "page")
    if kind == "split":
        body = _split_body(s)
    elif kind == "ledger":
        body = _ledger_body(s)
    else:
        body = "".join(f"<p>{b}</p>" for b in s["lines"])
        if s.get("photo"):
            body += f'<div class="ppage">{_photo(s["photo"])}</div>' 
    place = s.get("place", "right")
    align = {"right": "flex-end", "left": "flex-start", "centre": "center"}[place]
    art = ""
    if s.get("doodle"):
        art = (f'<div class="art" style="justify-content:{align}">'
               f'{doodles.get(s["doodle"])(s.get("width"))}</div>')
    # Marginalia live in the gutter left of the red line, the way anyone
    # actually annotates a page they are rereading.
    marg = ""
    if s.get("margin"):
        name, top = s["margin"]["doodle"], s["margin"].get("top", 320)
        marg = (f'<div class="marg" style="top:{top}px;transform:rotate('
                f'{s["margin"].get("tilt", -8)}deg)">'
                f'{doodles.get(name)(s["margin"].get("width", 64))}</div>')
    tilt = TORN_TILT if torn else 0
    pad = TORN_PAD if torn else PAD
    ws, hs = W - 2 * pad, H - 2 * pad
    # On a split or a ledger the red line is the divider, not the margin, so it
    # moves to the centre of the writing area and the text column widens to
    # match. Nothing else about the page changes.
    two_col = kind in ("split", "ledger")
    red_x = (TEXT_X + ws - 84) // 2 if two_col else MARGIN_X
    col_left = 96 if two_col else TEXT_X
    # A two-column slide is terse by nature and left the bottom half of
    # the sheet empty. Centre the block; a written page still starts at
    # the top, because that is where writing starts.
    col_justify = "center" if two_col else "flex-start"
    torn_css, torn_html = "", ""
    if torn:
        pts = tear_edge(hs, TEAR_DEPTH)
        poly = ", ".join(f"{x}px {y}px" for x, y in pts)
        poly += f", {ws}px {hs}px, {ws}px 0px"
        torn_css = TORN_CSS % {"WS": ws, "HS": hs, "POLY": poly, "SH": SHADOW}
        torn_html = ('<div class="fold"></div>',
                     '<div class="tape t1"></div><div class="tape t2"></div>')
    return f"""<!doctype html><meta charset="utf-8"><style>
{BASE.format(fb=fb, W=W, H=H, INK=INK)}
body{{background:{series['wash']};display:flex;align-items:center;
 justify-content:center}}
.sheet{{position:relative;width:{ws}px;height:{hs}px;
 background:{PAPER};border:{BORDER}px solid {INK};
 box-shadow:{SHADOW}px {SHADOW}px 0 {INK};overflow:hidden}}
{torn_css}
.rules{{position:absolute;inset:0;
 background-image:linear-gradient({RULE} 2px,transparent 2px);
 background-size:100% {GRID}px}}
.red{{position:absolute;top:0;left:{red_x}px;width:4px;height:100%;
 background:{RED};z-index:1}}
/* --- split: the red line stops being a margin and becomes a divider. Same
   ink, same page, doing a different job — which is also what this post argues.
   Both halves inherit the GRID line-height, so they sit on the same rules. */
.sp{{display:flex;align-items:flex-start}}
.half{{flex:1;min-width:0}}
.half.l{{padding-right:54px;text-align:right}}
.half.r{{padding-left:54px}}
.slab{{font-size:32px;line-height:{GRID}px;opacity:.62;letter-spacing:.06em}}
.sart{{display:flex;padding-top:10px}}
.half.l .sart{{justify-content:flex-end}}
.half.r .sart{{justify-content:flex-start}}
.sart svg{{filter:drop-shadow(0 2px 0 rgba(0,0,0,.14))}}
/* --- ledger: rows of matched pairs, so the reader can see for themselves that
   the two columns are the same until they are not. */
.lrow{{display:flex}}
.lrow p{{flex:1;min-width:0;margin:0}}
.lrow p:first-child{{padding-right:54px;text-align:right}}
.lrow p:last-child{{padding-left:54px}}
.lhead p{{font-size:32px;opacity:.62;letter-spacing:.06em}}
.lrow.diff p{{color:{ACCENT}}}
/* --- a photograph is stuck onto the page, not printed as part of it: white
   print border, a drop shadow so it sits above the paper, and tape across two
   opposite corners the way anything gets stuck into a scrapbook. */
.photo{{position:relative;display:inline-block;background:#fffdf7;
 padding:13px 13px 15px;box-shadow:7px 10px 14px rgba(40,26,14,.36);
 border:1px solid rgba(0,0,0,.10)}}
.photo img{{display:block}}
.pcap{{font-size:26px;line-height:1.15;padding:12px 4px 2px;opacity:.72;
 text-align:center}}
/* Tape: same stock as the torn-page tape, jagged ends, laid over the corner
   at 45 so it reads as holding the print down rather than decorating it. */
.photo .tp{{position:absolute;width:132px;height:40px;
 background:rgba(228,215,176,.66);
 box-shadow:0 2px 6px rgba(0,0,0,.22),inset 0 0 0 1px rgba(255,255,255,.34);
 clip-path:polygon(5%% 0,95%% 0,100%% 20%%,94%% 42%%,100%% 64%%,95%% 84%%,
 92%% 100%%,8%% 100%%,2%% 82%%,8%% 60%%,1%% 38%%,6%% 18%%)}}
.photo .tp.a{{top:-16px;left:-42px;transform:rotate(-42deg)}}
.photo .tp.b{{bottom:-16px;right:-42px;transform:rotate(-42deg)}}
.lphoto{{display:flex;justify-content:center;padding-bottom:26px}}
.ppage{{display:flex;justify-content:center;padding-top:18px}}
.col{{position:absolute;left:{col_left}px;right:84px;top:92px;bottom:70px;
 display:flex;flex-direction:column;z-index:2;
 justify-content:{col_justify}}}
.hd{{font-size:68px;line-height:84px;letter-spacing:-.01em;padding-bottom:14px}}
/* A border-bottom on an inline element hangs off the bottom of the em box. This
   hand font sits high in its em box, so that put the rule ~55px under the word
   and it read as a stray rule rather than an underline. Painted as a background
   instead: positioned as a percentage of the box, so it tracks the glyphs, and
   it costs no layout — which also means it cannot collide with body line 1. */
.hd u{{text-decoration:none;background-repeat:no-repeat;
 background-image:linear-gradient({INK},{INK});
 background-size:100% 5px;background-position:0 76%}}
.body{{font-size:{BODY}px;line-height:{GRID}px}}
.body p{{margin:0 0 {GRID}px 0}}
.body p:last-child{{margin-bottom:0}}
.body i{{font-style:normal;color:{ACCENT}}}
.art{{flex:1;display:flex;align-items:center;padding-top:8px}}
.art svg{{filter:drop-shadow(0 2px 0 rgba(0,0,0,.14))}}
.marg{{position:absolute;left:32px;width:{MARGIN_X - 52}px;display:flex;
 justify-content:center;z-index:2;opacity:.9}}
</style><body>
<div class="wrap">
<div class="sheet">
  <div class="rules"></div><div class="red"></div>
  {marg}
  <div class="col">
    <div class="hd">{s['heading']}</div>
    <div class="body">{body}</div>
    {art}
  </div>
  {torn_html[0] if torn else ''}
</div>
{torn_html[1] if torn else ''}
</div>
<script>
// Drop the body to the next whole rule below the heading, then phase the ruling
// so every line of writing sits on a line rather than between two.
//
// Wrapped in an IIFE, and the offset is NOT called `top`. A global `const top`
// collides with window.top, which is non-configurable, so the whole block threw
// SyntaxError at parse time and silently never ran — for every slide ever
// rendered from this file. The comment above described behaviour that was not
// happening; tools/design_gates.py caught it by measuring the ruling phase.
(function () {{
  const G = {GRID};
  const sheet = document.querySelector('.sheet');
  const hd = document.querySelector('.hd');
  const bd = document.querySelector('.body');
  const sr = sheet.getBoundingClientRect();
  const hr = hd.getBoundingClientRect();
  // +8, not +56. With 56 the ceil rounded past the next rule and left a
  // two-rule hole under every heading — invisible while the script was dead.
  const wanted = Math.ceil((hr.bottom - sr.top + 8) / G) * G;
  bd.style.marginTop = (wanted - (hr.bottom - sr.top)) + 'px';
  // Phase the ruling to the MEASURED first line, not to a constant. The old
  // `+ 48` was an eyeball guess and left every line 14px above its rule.
  // The gradient paints its rule at the top of each tile, so the background
  // offset IS the y of the first rule: put it at the first line's bottom.
  const rg = document.createRange();
  rg.selectNodeContents(bd.querySelector('p') || bd);
  const first = rg.getClientRects()[0];
  const ruleY = (first ? first.bottom : bd.getBoundingClientRect().top) - sr.top;
  document.querySelector('.rules').style.backgroundPosition =
    '0px ' + Math.round(ruleY) + 'px';
  // The tilt goes on LAST, after every measurement above is taken. Rotate first
  // and getBoundingClientRect starts returning the axis-aligned box of a
  // rotated element, which silently ruins the heading drop and the rule phase.
  const tilt = {tilt};
  if (tilt) document.querySelector('.wrap').style.transform =
    'rotate(' + tilt + 'deg)';
}})();
</script>
</body>"""


def build(fb: str, spec: dict) -> list[str]:
    series = series_for(spec)
    # A one-slide post is a page TORN OUT of the book, not a deck of one: ragged
    # binding edge, tape holding it back in, sitting askew. A deck's pages are
    # still bound, so they stay square.
    torn = len(spec["slides"]) == 1 and spec["slides"][0]["kind"] == "page"
    out = []
    for s in spec["slides"]:
        out.append(cover(fb, s, series) if s["kind"] == "cover"
                   else page(fb, s, series, torn=torn))
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("-")]
    src = ROOT / (args[0] if args else "content/post-04.yml")
    if not src.exists():
        print(f"no such spec: {src}", file=sys.stderr)
        return 1
    if not FONT.exists():
        print(f"font missing: {FONT}", file=sys.stderr)
        return 1

    spec = yaml.safe_load(src.read_text(encoding="utf-8"))
    # Two treatments of the same post are two specs with the same `post:`
    # number, and they were overwriting each other's output folder. A spec whose
    # stem is not exactly post-NN gets its own folder named after the file.
    stem = src.stem
    out = ROOT / "out" / (f"post{spec['post']:02d}"
                          if stem == f"post-{spec['post']:02d}" else stem)
    out.mkdir(parents=True, exist_ok=True)
    for stale in out.glob("slide-*.png"):
        stale.unlink()

    fb = b64(FONT)
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for i, html in enumerate(build(fb, spec), 1):
            pg.set_content(html, wait_until="load")
            pg.evaluate("document.fonts.ready")
            f = out / f"slide-{i:02d}.png"
            pg.screenshot(path=str(f), clip={"x": 0, "y": 0,
                                             "width": W, "height": H})
            paths.append(f)
            print(f"  rendered {f.name}")
        b.close()

    imgs = [Image.open(q).convert("RGB") for q in paths]
    pdf = out / f"post-{spec['post']:02d}-diary.pdf"
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=96.0)
    print(f"\n  {pdf.name}  {len(imgs)} pages  {pdf.stat().st_size / 1024:.0f} KB")
    # A single card is a format in its own right (gtm-post §6: text + image),
    # not a short carousel, so it is exempt from the slide-count rule.
    if len(imgs) > 1 and not 8 <= len(imgs) <= 12:
        print(f"  WARNING: gtm-post §6 wants 8-12 slides, this deck has {len(imgs)}",
              file=sys.stderr)
    if "--open" in argv:
        subprocess.run(["explorer", str(out).replace("/", "\\")], check=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
