"""Post 3 carousel — DRAFT 3.

Slide 1  big_stat inverted: the number is the object.
Slide 2  three pain points, each holding sub-points; a lens over the one that worked.
Slide 3  one continuous loop, the tools stationed around it.

Motif: moire — two families of near-parallel bowed curves crossing at a shallow
angle, the interference being the subject. Ported from `_shape_moire`.

Note, recorded rather than argued: the engine lists moire in `wash_unplaceable`
because it is full-field and has no corner to sit clear of copy, and measures it
at 3.5% ink against 1.95% for the next busiest. Requested anyway, so it runs at
roughly half the opacity the other figures use.

    python render_post3_draft3.py
"""

import base64
import math
import os
import pathlib
import random

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
# FAINT=1 renders the figure at the literal opacities the moire version used
# (0.055/0.048/0.038) rather than at values matched to eight arcs.
FAINT = bool(os.environ.get("FAINT"))
ALPHA = (0.055, 0.048, 0.038) if FAINT else (0.24, 0.21, 0.12)
OUT = ROOT / "out" / "post03" / ("draft3-faint" if FAINT else "draft3")
LOGOS = ROOT / "assets" / "logos"
FONT = pathlib.Path(
    r"C:\Users\TheMaskedGriffin\AppData\Local\Temp\claude"
    r"\C--Users-TheMaskedGriffin\c9caf156-b88b-4757-b2d7-f16b9e221774"
    r"\scratchpad\wimpy\DiaryOfAWimpyKidFontRegular.ttf"
)

W, H = 1080, 1350

GRAD = ("linear-gradient(45deg,"
        "#FFE4B2 0%,#FEDCB9 12%,#F8DDC0 25%,#B3C7DF 50%,"
        "#A3BCDA 62%,#829FC7 75%,#7599C9 88%,#6488B8 100%)")
INK = "#16212E"
MUTED = "#5A6B80"
ACCENT = "#A85D1A"
UMBER  = "#6B3A16"   # warm umber, titles and sublines
UMBER_L = "#A35A18"  # the quieter half of a subline: saturated, not pale
LINE = "#4E6D97"


def b64(p: pathlib.Path) -> str:
    return base64.b64encode(p.read_bytes()).decode()


def logo_src(name: str) -> str:
    svg, png = LOGOS / f"{name}.svg", LOGOS / f"{name}.png"
    return (f"data:image/svg+xml;base64,{b64(svg)}" if svg.exists()
            else f"data:image/png;base64,{b64(png)}")


def moire(seed: str, stroke: float, opacity: float,
          fx: float = 0.60, fy: float = 0.46, rot_deg: float = -34.0) -> str:
    """Two families of near-parallel curves crossing at a shallow angle.

    The interference between them is the subject, so the crossing angle stays
    small — past about 15 degrees they stop interfering and read as a grid.
    """
    rnd = random.Random(seed)
    F = (fx * W, fy * H)
    m = max(W, H)
    L = m * 1.6
    rad = math.radians(rot_deg)
    cos_r, sin_r = math.cos(rad), math.sin(rad)

    def rot(x, y):
        dx, dy = x - F[0], y - F[1]
        return (F[0] + dx * cos_r - dy * sin_r, F[1] + dx * sin_r + dy * cos_r)

    out = []
    for fam, tilt in ((0, 0.0), (1, rnd.uniform(5.0, 13.0))):
        n = rnd.randint(15, 19)
        gap = m * rnd.uniform(0.026, 0.038)
        bow = m * rnd.uniform(0.05, 0.10) * (1 if fam == 0 else -1)
        a = math.radians(tilt)
        for i in range(n):
            off = (i - (n - 1) / 2.0) * gap
            pts = []
            for k in range(40):
                t = k / 39.0
                x = -L / 2 + L * t
                y = off + bow * math.sin(math.pi * t)
                pts.append(rot(F[0] + x * math.cos(a) - y * math.sin(a),
                               F[1] + x * math.sin(a) + y * math.cos(a)))
            out.append("M " + " L ".join(f"{px:.0f} {py:.0f}" for px, py in pts))
    paths = "".join(f'<path d="{d}"/>' for d in out)
    return (f'<svg class="fig" viewBox="0 0 {W} {H}">'
            f'<g fill="none" stroke="{INK}" stroke-width="{stroke}" '
            f'opacity="{opacity}">{paths}</g></svg>')


RAY = "#D2883C"   # warmer than the accent; this is sunlight, not a highlight


def sunrays(seed: str, stroke: float, opacity: float) -> str:
    """Nested open arcs radiating from just off the bottom-left corner.

    Same construction as the engine's `_shape_contour` — each ring carries its
    own wobble and its own drifting start angle so they never nest tidily — but
    the focus sits in the warm corner of the ramp and the spans are held to the
    visible quadrant, so the arcs read as rays leaving the sun rather than as
    rings around a centre.
    """
    rnd = random.Random(seed)
    F = (-0.05 * W, 1.05 * H)
    n = rnd.randint(8, 10)
    base = 380
    step = rnd.uniform(178, 205)
    wob = rnd.uniform(0.04, 0.08)
    phase = rnd.uniform(0, 6.28)
    out = []
    for i in range(n):
        r = base + step * i
        a0 = -94 + rnd.uniform(-5, 5) + i * rnd.uniform(-1.6, 1.6)
        span = rnd.uniform(94, 104)
        pts = []
        for k in range(50):
            a = math.radians(a0 + span * k / 49.0)
            rr = r * (1 + wob * math.sin(a * 2.0 + phase + i * 0.35))
            pts.append((F[0] + math.cos(a) * rr, F[1] + math.sin(a) * rr))
        out.append("M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts))
    paths = "".join(f'<path d="{d}"/>' for d in out)
    return (f'<svg class="fig" viewBox="0 0 {W} {H}">'
            f'<g fill="none" stroke="{RAY}" stroke-width="{stroke}" stroke-linecap="round" '
            f'opacity="{opacity}">{paths}</g></svg>')


def head(fb: str, extra: str = "") -> str:
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Hand';src:url(data:font/ttf;base64,{fb}) format('truetype');font-display:block}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{position:relative;background:{GRAD};
 font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;
 -webkit-font-smoothing:antialiased;color:{INK}}}
.fig{{position:absolute;inset:0;z-index:0;pointer-events:none}}
.tag{{position:absolute;z-index:3;left:96px;right:96px;top:92px;
 font-family:'Hand',ui-sans-serif,sans-serif;
 font-size:124px;line-height:1.04;letter-spacing:0;color:{UMBER};
 text-align:center;text-wrap:balance}}
.tag .tnr{{font-family:"Times New Roman",Times,serif;font-size:.86em;
 font-style:italic;letter-spacing:-.01em}}
.tag::after{{content:"";display:block;width:104px;height:6px;border-radius:3px;
 background:{RAY};margin:32px auto 0}}
.well{{position:absolute;z-index:3;left:96px;right:96px;bottom:104px}}
.hand{{font-family:'Hand',ui-sans-serif,sans-serif}}
{extra}
</style></head><body>"""


# ------------------------------------------------------------------ 01 ----
def slide1(fb: str) -> str:
    extra = f"""
/* Slide 1 has ~800px of content in a 1350px frame. Pinning the block to the
   bottom pooled the slack in the middle; centring inside a bottom well split it
   into two holes. One centred column puts all the slack in the margins, where
   it reads as air rather than as a gap. */
body{{display:flex;flex-direction:column;justify-content:center;align-items:center;
 padding:0 96px;text-align:center}}
.tag{{position:static;left:auto;right:auto;top:auto}}
.well{{position:static;left:auto;right:auto;top:auto;bottom:auto;width:100%;margin-top:58px}}
.focal{{font-size:112px;line-height:1.0;color:{ACCENT}}}
.said{{margin-top:44px;font-family:'Hand',sans-serif;font-size:56px;line-height:1.2;color:{UMBER}}}
.said em{{font-style:normal;display:block;margin-top:16px;color:{UMBER_L};font-size:48px}}
"""
    return head(fb, extra) + sunrays("s1", 4.2, ALPHA[0]) + f"""
<div class="tag">Dangers of the <span class="tnr">&ldquo;Theoretical ICP&rdquo;</span></div>
<div class="well">
  <p class="focal hand">5 months.<br>~0 replies.</p>
  <p class="said">We thought we knew what they wanted.
  <em>They didn't even bother telling us we were wrong.</em></p>
</div>
</body></html>"""


# ------------------------------------------------------------------ 02 ----
def slide2(fb: str) -> str:
    """Three pain points, each holding sub-points. A lens over the one that worked."""
    extra = f"""
.boxes{{position:absolute;z-index:3;left:96px;right:96px;top:412px;display:flex;gap:24px}}
.bx{{flex:1;height:268px;border:4px solid rgba(22,33,46,.22);border-radius:22px;
 padding:22px 20px;display:flex;flex-direction:column;gap:17px;
 background:rgba(255,255,255,.18)}}
.bx .cap{{display:flex;justify-content:space-between;align-items:center;
 font-size:22px;font-weight:700;letter-spacing:.12em;color:{MUTED};margin-bottom:3px}}
.bx .cap i{{font-style:normal;font-size:30px;line-height:1;color:{MUTED};opacity:.85}}
.bx u{{display:block;height:14px;border-radius:7px;background:rgba(22,33,46,.24);text-decoration:none}}
.bx u.s{{width:74%}} .bx u.m{{width:88%}} .bx u.l{{width:62%}}
.bx u.win{{background:{ACCENT};width:82%;box-shadow:0 0 0 6px rgba(168,93,26,.20)}}
.tether{{position:absolute;z-index:2;left:540px;top:680px;width:5px;height:104px;
 background:{ACCENT};opacity:.6;transform:translateX(-50%)}}
.lens{{position:absolute;z-index:4;left:540px;top:924px;transform:translate(-50%,-50%);
 width:292px;height:292px;border-radius:50%;border:11px solid {ACCENT};
 background:rgba(255,255,255,.93);display:flex;flex-direction:column;
 align-items:center;justify-content:center;gap:15px}}
.lens u{{display:block;width:172px;height:29px;border-radius:15px;background:{ACCENT};
 text-decoration:none}}
.lens span{{font-size:24px;font-weight:700;letter-spacing:.08em;color:{ACCENT};text-align:center;
 line-height:1.28}}
.lens::after{{content:"";position:absolute;right:-60px;bottom:-27px;width:98px;height:18px;
 background:{ACCENT};border-radius:9px;transform:rotate(42deg)}}
.said{{font-family:'Hand',sans-serif;font-size:58px;line-height:1.2;color:{UMBER_L}}}
.said em{{font-style:normal;display:block;margin-top:12px;color:{UMBER}}}
"""
    # Every box is marked failed, including the one holding the winner. The
    # accent is on a single BAR, never on a box — highlighting box 2 read as
    # "pain point 2 worked", which is the opposite of what happened.
    def box(i):
        bars = ('<u class="m"></u><u class="win"></u><u class="s"></u>' if i == 2
                else '<u class="s"></u><u class="m"></u><u class="l"></u>')
        return (f'<div class="bx"><div class="cap"><span>PAIN POINT {i}</span>'
                f'<i>&#10005;</i></div>{bars}</div>')

    return head(fb, extra) + sunrays("s2", 4.0, ALPHA[1]) + f"""
<div class="tag">Pain Point Rochambeau</div>
<div class="boxes">{box(1)}{box(2)}{box(3)}</div>
<div class="tether"></div>
<div class="lens"><u></u><span>THE SUB-POINT<br>THAT LANDED</span></div>
<div class="well">
  <p class="said">Even a broken clock is right twice a day.
  <em>Spray and pray is the only way.</em></p>
</div>
</body></html>"""


# ------------------------------------------------------------------ 03 ----
def slide3(fb: str) -> str:
    """The real topology.

    Apollo and Clay in parallel, then Instantly and Dripify in parallel. Those
    fork into replies and demos. Demos run Whisper then Avoma into Claude;
    replies go straight to Claude. Claude feeds back to the top.

    Stage labels were dropped rather than shrunk: at this box width they wrapped
    onto two lines and the second line sat over the border. The boxes plus the
    logos already say what each stage is.
    """
    extra = f"""
.wires{{position:absolute;inset:0;z-index:1}}
.stage{{position:absolute;z-index:3;transform:translate(-50%,-50%);
 border:4px solid rgba(78,109,151,.55);border-radius:24px;
 background:rgba(255,255,255,.28);padding:18px 24px 14px;display:flex;gap:28px}}
.cw{{display:flex;flex-direction:column;align-items:center;gap:8px}}
.chip{{width:84px;height:84px;background:#fff;border-radius:20px;display:flex;
 align-items:center;justify-content:center;box-shadow:0 4px 16px rgba(22,33,46,.20)}}
.chip img{{width:66%;height:66%;object-fit:contain}}
.cw b{{font-size:24px;font-weight:600;color:{INK}}}
.solo{{position:absolute;z-index:3;transform:translate(-50%,-50%);
 display:flex;flex-direction:column;align-items:center;gap:8px}}
.pt{{position:absolute;z-index:3;transform:translate(-50%,-50%);
 display:flex;flex-direction:column;align-items:center;gap:9px}}
.pt i{{width:32px;height:32px;border-radius:50%;background:{ACCENT};
 box-shadow:0 0 0 8px rgba(168,93,26,.18);font-style:normal}}
.pt b{{font-size:26px;font-weight:700;color:{ACCENT}}}
.loop{{position:absolute;z-index:3;left:96px;top:600px;
 writing-mode:vertical-rl;transform:rotate(180deg);
 white-space:nowrap;font-size:24px;font-weight:700;letter-spacing:.13em;color:{ACCENT}}}
"""

    def cw(key, label):
        return (f'<div class="cw"><div class="chip"><img src="{logo_src(key)}"></div>'
                f'<b>{label}</b></div>')

    def dn(x, y):    # arrowhead pointing down
        return f'<path d="M {x} {y} l-13 -22 l26 0 z" fill="{LINE}"/>'

    def lf(x, y):    # pointing left
        return f'<path d="M {x} {y} l22 -13 l0 26 z" fill="{LINE}"/>'

    return head(fb, extra) + sunrays("s3", 3.4, ALPHA[2]) + f"""
<div class="tag">The Engine</div>

<svg class="wires" viewBox="0 0 {W} {H}">
  <path d="M 540 458 V 502" stroke="{LINE}" stroke-width="6" fill="none"/>{dn(540, 506)}
  <path d="M 540 674 V 714 H 300 V 754" stroke="{LINE}" stroke-width="6" fill="none"/>
  <path d="M 540 714 H 760 V 754" stroke="{LINE}" stroke-width="6" fill="none"/>
  {dn(300, 758)}{dn(760, 758)}
  <path d="M 760 856 V 900" stroke="{LINE}" stroke-width="6" fill="none"/>{dn(760, 904)}
  <path d="M 760 1002 V 1042" stroke="{LINE}" stroke-width="6" fill="none"/>{dn(760, 1046)}
  <path d="M 300 856 V 1042" stroke="{LINE}" stroke-width="6" fill="none"/>{dn(300, 1046)}
  <path d="M 676 1148 H 386" stroke="{LINE}" stroke-width="6" fill="none"/>{lf(382, 1148)}
  <path d="M 300 1238 V 1282 H 140 V 376 H 380" stroke="{ACCENT}" stroke-width="6"
        fill="none" stroke-dasharray="17 13"/>
  <path d="M 384 376 l-22 -13 l0 26 z" fill="{ACCENT}"/>
</svg>

<div class="stage" style="left:540px;top:376px">{cw('apollo','Apollo')}{cw('clay','Clay')}</div>
<div class="stage" style="left:540px;top:592px">{cw('instantly','Instantly')}{cw('dripify','Dripify')}</div>

<div class="pt" style="left:300px;top:804px"><i></i><b>replies</b></div>
<div class="pt" style="left:760px;top:804px"><i></i><b>demos</b></div>

<div class="solo" style="left:760px;top:952px">{cw('openai','Whisper')}</div>
<div class="solo" style="left:760px;top:1098px">{cw('avoma','Avoma')}</div>
<div class="solo" style="left:300px;top:1148px">{cw('claude','Claude')}</div>

<div class="loop">BETTER EVERY CAMPAIGN</div>
</body></html>"""


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    fb = base64.b64encode(FONT.read_bytes()).decode()
    paths = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for i, html in enumerate([slide1(fb), slide2(fb), slide3(fb)], 1):
            pg.set_content(html, wait_until="load")
            pg.evaluate("document.fonts.ready")
            out = OUT / f"slide-{i:02d}.png"
            pg.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": W, "height": H})
            paths.append(out)
            print(f"  rendered {OUT.name}/{out.name}")
        b.close()
    imgs = [Image.open(p).convert("RGB") for p in paths]
    pdf = OUT / ("theoretical-icp-draft3-faint.pdf" if FAINT else "theoretical-icp-draft3.pdf")
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=96.0)
    print(f"\n  {pdf.name}  {len(imgs)} pages  {pdf.stat().st_size/1024:.0f} KB")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
