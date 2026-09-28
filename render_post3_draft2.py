"""Post 3 carousel — theoretical ICPs, the pain-point lens, the engine.

Draft 2 layout, restored: headline top-left in the handwriting face, content
flowing down the left, numeral top-right. Roughly 20 words a slide.

Motif is the one change. Draft 2 drew plain concentric circles, which the engine
rejects by name — "a set of concentric rings is a bullseye, a closed figure with
a centre, which is the opposite of an open shape." This is the real
`_shape_contour`: nested arcs of 110-190 degrees with drifting start angles and
a slow per-ring wobble, so they never close and never nest tidily.

    python render_post3_carousel.py
"""

import base64
import math
import pathlib
import random

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "out" / "post03" / "draft2"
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
LINE = "#5E7CA8"


def b64(p: pathlib.Path) -> str:
    return base64.b64encode(p.read_bytes()).decode()


def logo_src(name: str) -> str:
    svg, png = LOGOS / f"{name}.svg", LOGOS / f"{name}.png"
    return (f"data:image/svg+xml;base64,{b64(svg)}" if svg.exists()
            else f"data:image/png;base64,{b64(png)}")


def chip(name: str, label: str, size: int = 116) -> str:
    return (f'<div class="cw"><div class="chip" style="width:{size}px;height:{size}px">'
            f'<img src="{logo_src(name)}"></div><div class="cl">{label}</div></div>')


def contour(seed: str, stroke: float, opacity: float,
            fx: float = 0.90, fy: float = 0.84) -> str:
    """Nested open arcs, like elevation lines round a peak that is off-frame.

    Ported from the engine's `_shape_contour`. Each ring carries its own slow
    wobble and its own drifting start angle, and spans stay between 110 and 190
    degrees — past about 210 they close up and the figure becomes a bullseye.
    """
    rnd = random.Random(seed)
    F = (fx * W, fy * H)
    m = max(W, H)
    n = rnd.randint(7, 10)
    base = m * rnd.uniform(0.16, 0.24)
    step = m * rnd.uniform(0.078, 0.115)
    wob = rnd.uniform(0.05, 0.11)
    phase = rnd.uniform(0, 6.28)
    a_drift = rnd.uniform(-44, 44)
    out = []
    for i in range(n):
        r = base + step * i
        a0 = rnd.uniform(-40, 30) + a_drift * i
        span = rnd.uniform(110, 190)
        pts = []
        for k in range(45):
            t = a0 + span * k / 44.0
            a = math.radians(t)
            rr = r * (1 + wob * math.sin(a * 2.0 + phase + i * 0.35))
            pts.append((F[0] + math.cos(a) * rr, F[1] + math.sin(a) * rr))
        d = "M " + " L ".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        out.append(f'<path d="{d}"/>')
    return (f'<svg class="fig" viewBox="0 0 {W} {H}">'
            f'<g fill="none" stroke="{INK}" stroke-width="{stroke}" stroke-linecap="round" '
            f'opacity="{opacity}">{"".join(out)}</g></svg>')


def braid(seed: str, stroke: float, opacity: float,
          fx: float = 0.78, fy: float = 0.26, rot_deg: float = -38.0) -> str:
    """Strands weaving around a common axis, crossing repeatedly.

    Ported from the engine's `_shape_braid`. Phase offsets rather than a shared
    envelope — strands that swell together read as a ribbon, which closes the
    shape. Crossing is the point.
    """
    rnd = random.Random(seed)
    F = (fx * W, fy * H)
    m = max(W, H)
    n = rnd.randint(5, 8)
    L = m * 1.6
    amp = m * rnd.uniform(0.07, 0.13)
    cycles = rnd.uniform(0.9, 1.55)
    taper = rnd.uniform(0.35, 0.7)
    rad = math.radians(rot_deg)
    cos_r, sin_r = math.cos(rad), math.sin(rad)

    def rot(x, y):
        dx, dy = x - F[0], y - F[1]
        return (F[0] + dx * cos_r - dy * sin_r, F[1] + dx * sin_r + dy * cos_r)

    out = []
    for i in range(n):
        ph = 6.28 * i / float(n)
        drift = (i - (n - 1) / 2.0) * m * 0.105
        pts = []
        for k in range(70):
            t = k / 69.0
            x = F[0] - L / 2 + L * t
            env = 1.0 - taper * abs(2 * t - 1) ** 1.6
            y = F[1] + drift + amp * env * math.sin(6.28 * cycles * t + ph)
            pts.append(rot(x, y))
        d = "M " + " L ".join(f"{px:.0f} {py:.0f}" for px, py in pts)
        out.append(f'<path d="{d}"/>')
    return (f'<svg class="fig" viewBox="0 0 {W} {H}">'
            f'<g fill="none" stroke="{INK}" stroke-width="{stroke}" stroke-linecap="round" '
            f'opacity="{opacity}">{"".join(out)}</g></svg>')


# Swap this to `contour` to go back. Nothing else in the file changes.
FIGURE = braid


def head(fb: str, extra: str = "") -> str:
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'Hand';src:url(data:font/ttf;base64,{fb}) format('truetype');font-display:block}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{position:relative;background:{GRAD};padding:120px 100px 130px;
 display:flex;flex-direction:column;isolation:isolate;
 font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;
 -webkit-font-smoothing:antialiased;color:{INK}}}
.fig{{position:absolute;inset:0;z-index:0;pointer-events:none}}
body>*:not(.fig):not(.num){{position:relative;z-index:2}}
.num{{position:absolute;z-index:2;right:100px;top:62px;font-size:44px;line-height:1;
 color:{INK};opacity:.40;font-family:'Hand',sans-serif}}
.hand{{font-family:'Hand',ui-sans-serif,sans-serif}}
.h{{font-size:118px;line-height:1.02;color:{INK}}}
.h.sm{{font-size:100px}}
.cw{{display:flex;flex-direction:column;align-items:center;gap:16px}}
.chip{{background:#fff;border-radius:28px;display:flex;align-items:center;justify-content:center;
 box-shadow:0 5px 22px rgba(22,33,46,.16)}}
.chip img{{width:66%;height:66%;object-fit:contain}}
.cl{{font-size:30px;font-weight:600;color:{INK}}}
{extra}
</style></head><body>"""


# ------------------------------------------------------------------ 01 ----
def slide1(fb: str) -> str:
    extra = f"""
.line{{margin-top:56px;font-size:52px;line-height:1.34;color:{INK};font-weight:500;max-width:840px}}
.stat{{margin-top:auto;display:flex;gap:110px;align-items:flex-end}}
.stat b{{font-family:'Hand',sans-serif;font-size:150px;line-height:.9;color:{ACCENT};display:block}}
.stat span{{display:block;margin-top:18px;font-size:34px;color:{MUTED};font-weight:600}}
"""
    return head(fb, extra) + FIGURE("s1", 4.0, 0.20) + f"""
<p class="h hand">Dangers of<br>the "Theoretical<br>ICP"</p>
<p class="line">People we reasoned into wanting the product.<br>They didn't.</p>
<div class="stat">
  <div><b>5</b><span>months</span></div>
  <div><b>~0</b><span>replies</span></div>
</div>
<span class="num">01</span>
</body></html>"""


# ------------------------------------------------------------------ 02 ----
def slide2(fb: str) -> str:
    extra = f"""
.pills{{margin-top:76px;display:flex;gap:24px}}
.pill{{flex:1;border:4px solid rgba(22,33,46,.22);border-radius:24px;padding:34px 10px;
 text-align:center;font-size:32px;font-weight:700;letter-spacing:.06em;color:{MUTED}}}
.pill.hit{{border-color:{ACCENT};color:{ACCENT};background:rgba(255,255,255,.34)}}
.stem{{width:6px;height:74px;background:{ACCENT};margin:0 auto;opacity:.8}}
.lens{{width:520px;height:520px;border-radius:50%;border:10px solid {ACCENT};
 background:rgba(255,255,255,.72);margin:0 auto;display:flex;align-items:center;
 justify-content:center;padding:52px;text-align:center;position:relative}}
.lens p{{font-size:54px;line-height:1.22;font-weight:700;color:{INK}}}
.lens::after{{content:"";position:absolute;right:-72px;bottom:-34px;width:108px;height:20px;
 background:{ACCENT};border-radius:10px;transform:rotate(42deg)}}
"""
    pills = "".join(
        f'<div class="pill{" hit" if i == 1 else ""}">{i+1}</div>' for i in range(3)
    )
    return head(fb, extra) + FIGURE("s2", 4.0, 0.18) + f"""
<p class="h sm hand">Pain Point<br>Rochambeau</p>
<div class="pills">{pills}</div>
<div class="stem"></div>
<div class="lens"><p>A sub-point<br>of one<br>of them</p></div>
<span class="num">02</span>
</body></html>"""


# ------------------------------------------------------------------ 03 ----
def slide3(fb: str) -> str:
    extra = f"""
.ret{{margin:44px 0 30px;display:flex;align-items:center;gap:18px;
 font-size:27px;font-weight:700;letter-spacing:.12em;color:{ACCENT}}}
.ret i{{flex:1;height:5px;background:{ACCENT};position:relative;font-style:normal}}
.ret i::before{{content:"";position:absolute;left:-1px;top:-10px;
 border-top:12px solid transparent;border-bottom:12px solid transparent;border-right:17px solid {ACCENT}}}
.cols{{display:flex;gap:40px}}
.col{{flex:1;display:flex;flex-direction:column;align-items:center;gap:18px}}
.ch{{font-size:28px;font-weight:700;letter-spacing:.16em;color:{INK};opacity:.55}}
.band{{display:flex;gap:30px;justify-content:center}}
.v{{width:6px;height:46px;background:{LINE};position:relative}}
.v.dn::after{{content:"";position:absolute;left:-10px;bottom:-4px;
 border-left:12px solid transparent;border-right:12px solid transparent;border-top:16px solid {LINE}}}
.v.up::after{{content:"";position:absolute;left:-10px;top:-4px;
 border-left:12px solid transparent;border-right:12px solid transparent;border-bottom:16px solid {LINE}}}
.joins{{display:flex;gap:40px;margin-top:8px}}
.joins>div{{flex:1;display:flex;justify-content:center}}
.bar{{margin-top:8px;border:5px solid {LINE};border-radius:24px;padding:26px;
 text-align:center;font-size:40px;font-weight:700;color:{INK};background:rgba(255,255,255,.42)}}
"""
    return head(fb, extra) + FIGURE("s3", 3.2, 0.09) + f"""
<p class="h sm hand">The engine</p>
<div class="ret"><span>BETTER EVERY CAMPAIGN</span><i></i></div>
<div class="cols">
  <div class="col"><div class="ch">OUTBOUND</div>
    <div class="band">{chip('apollo','Apollo')}{chip('clay','Clay')}</div>
    <div class="v dn"></div>
    <div class="band">{chip('instantly','Instantly')}{chip('dripify','Dripify')}</div>
  </div>
  <div class="col"><div class="ch">FEEDBACK</div>
    <div class="band">{chip('claude','Claude')}</div>
    <div class="v up"></div>
    <div class="band">{chip('openai','Whisper')}{chip('avoma','Avoma')}</div>
  </div>
</div>
<div class="joins"><div><span class="v dn"></span></div><div><span class="v up"></span></div></div>
<div class="bar">replies &amp; demo calls</div>
<span class="num">03</span>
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
            print(f"  rendered {out.name}")
        b.close()
    imgs = [Image.open(p).convert("RGB") for p in paths]
    pdf = OUT / "theoretical-icp.pdf"
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=96.0)
    print(f"\n  {pdf.name}  {len(imgs)} pages  {pdf.stat().st_size/1024:.0f} KB")
    for im in imgs:
        assert im.size == (W, H)
    print(f"  all pages {W}x{H} (4:5)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
