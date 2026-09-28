"""Render a LinkedIn document carousel to 1080x1350 PNGs and one multi-page PDF.

Standalone: reads slide copy from SLIDES below, embeds the handwriting font as
base64 so headless Chromium has it, screenshots each slide at exact pixel size,
then stacks them into a PDF LinkedIn will accept as a document post.

    python render_carousel.py

Outputs to out/:
    slide-01.png ... slide-05.png    1080x1350 each
    gtm-engineer-roles.pdf           5 pages, 4:5
    caption.txt                      the post copy, ready to paste
"""

import base64
import pathlib
import sys

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "out"
FONT = pathlib.Path(
    r"C:\Users\TheMaskedGriffin\AppData\Local\Temp\claude"
    r"\C--Users-TheMaskedGriffin\c9caf156-b88b-4757-b2d7-f16b9e221774"
    r"\scratchpad\wimpy\DiaryOfAWimpyKidFontRegular.ttf"
)

W, H = 1080, 1350

# --- palette ---------------------------------------------------------------
PAPER, RULE = "#F4EFE4", "#DDD3C2"
CRIM_D, CRIM, CRIM_H = "#6E0C1C", "#A81C2E", "#C4342E"
BRASS, BRASS_L = "#8A6A24", "#A98936"
ICE, INK, ASH, ASH_L = "#1F6C8C", "#1C1714", "#6B6157", "#9A9086"

# --- slides ----------------------------------------------------------------
# kind: cover | pillar | close
SLIDES = [
    {
        "kind": "cover",
        "wash": "br",
        "title": "What are<br>GTM<br>Engineers",
        "byline": "Roles and responsibilities",
    },
    {
        "kind": "pillar",
        "numeral": "i.",
        "title": "CRM<br>Management",
        "rail": 0,
        "bullets": [
            "Source of truth for the funnel",
            "Metric tracking, exec dashboards",
            "Suppression lists, lead routing",
            "SDR enablement, CRM workflows",
            "UTM tracking, channel performance",
            ("Not MQLs. SQLs that close.", "key"),
        ],
    },
    {
        "kind": "pillar",
        "numeral": "ii.",
        "title": "Automated<br>Outbound",
        "rail": 1,
        "bullets": [
            "Where the role actually started",
            "SPF, DKIM, DMARC, warmup",
            "Deliverability before clever copy",
            "ICP selection, sending at scale",
            ("Still the cheapest lead source", "key"),
        ],
    },
    {
        "kind": "pillar",
        "numeral": "iii.",
        "title": "AI<br>Workflows",
        "rail": 2,
        "bullets": [
            "Creative, backlinks, blogs, ads",
            "GEO/AEO: cited, not ranked tenth",
            "Scrapers for sources Apify misses",
            "Signal engines on job boards",
            ("Twelve-person team, three people", "key"),
        ],
    },
    {
        "kind": "close",
        "wash": "tl",
        "title": "What's missing<br>from this list?",
        "byline": "Tell me in the comments",
    },
]

CAPTION = """The actual responsibilities of a GTM Engineer, in the Indian context.

They revolve around 3 pillars.

(i) CRM Management
The title Engineer may be fancy, but we are first and foremost marketers. Knowing the funnel in and out, how it works and where it breaks, it is all on your CRM. That is the absolute source of truth. Metric tracking, suppression lists, lead routing, SDR enablement, CRM workflows, UTM tracking, channel performance, plus dashboards your C-level can actually act on.

And the point of all of it: my job is not to hand over MQLs, it is to hand over SQLs that close. A good GTM Engineer lives and breathes on their CRM.

(ii) Automated Outbound
This is what GTM Engineers started out as. Clay coined the term, and back then it simply meant anyone who could operate a Clay table. The role has extended far beyond that now. SPF, DKIM and DMARC, warming up inboxes, deliverability, proper ICP selection, sending at scale. Honestly, still the cheapest and most efficient way to get leads today, even after Clay's price rise this year.

How can you call yourself a marketer if you cannot generate leads?

(iii) AI Workflows
Now comes the fun stuff. How I pitch myself: someone who reduces a 12 person marketing team to 3.

Automations for creative content, website backlinks, blogs, articles and case studies, Google Ads optimisation. GEO/AEO, so you get cited by ChatGPT and Perplexity instead of sitting tenth on Google.

Scrapers for the sources Apify cannot cover on its own, the Meta Ad Library and franchise disclosure filings, which cuts your waterfall enrichment spend.

Signal engines for your specific ICP: job boards, LinkedIn engagement, RB2B. Paid tools do not cover everything, and often are not worth the overhead.

The thing about the Indian market is that founders and recruiters do not actually know what they want. They want to jump on the GTM Engineer hype train, but their expectations are very different from what the role actually prepares you for. I have had my fair share of those conversations.

This role will keep changing. This is just what I have seen so far. If I missed something, tell me in the comments.

#GTMEngineering"""


def arcs(anchor: str, stroke: str, width: float, op_a: float) -> str:
    """Concentric ripple arcs centred outside the canvas so they bleed off two edges."""
    cx, cy = (232, 238) if anchor == "br" else (-34, 14)
    x1, y1, x2, y2 = (1, 1, 0, 0) if anchor == "br" else (0, 0, 1, 1)
    circles = "".join(
        f'<circle cx="{cx}" cy="{cy}" r="{r}"/>' for r in (76, 108, 142, 180, 220)
    )
    uid = f"g{anchor}{int(op_a * 100)}{int(width * 100)}"
    return f"""<svg class="fig" viewBox="0 0 200 250" preserveAspectRatio="none">
  <defs><linearGradient id="{uid}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">
    <stop offset="0" stop-color="{stroke}" stop-opacity="{op_a}"/>
    <stop offset="1" stop-color="{CRIM}" stop-opacity="0"/>
  </linearGradient></defs>
  <g fill="none" stroke="url(#{uid})" stroke-width="{width}">{circles}</g>
</svg>"""


def wash_css(kind: str) -> str:
    if kind == "br":
        pos = "92% 98%"
    elif kind == "tl":
        pos = "8% 4%"
    else:
        return (
            f"radial-gradient(110% 80% at 96% 100%, rgba(168,28,46,.13) 0%,"
            f" rgba(110,12,28,.05) 45%, rgba(244,239,228,0) 78%), {PAPER}"
        )
    return (
        f"radial-gradient(120% 88% at {pos}, rgba(196,52,46,.42) 0%,"
        f" rgba(168,28,46,.26) 30%, rgba(110,12,28,.10) 58%,"
        f" rgba(244,239,228,0) 82%), {PAPER}"
    )


def rail(active: int, total: int = 5) -> str:
    ticks = "".join(
        f'<i class="{"on" if i == active else ""}"></i>' for i in range(total)
    )
    return f'<div class="rail">{ticks}</div>'


def slide_html(s: dict, idx: int, font_b64: str) -> str:
    kind = s["kind"]
    is_hero = kind in ("cover", "close")
    body_bg = wash_css(s.get("wash", "faint"))

    if is_hero:
        fig = arcs(s["wash"], CRIM_D, 1.7, 0.50)
        title_cls = "focal" if kind == "cover" else "cta"
        by_cls = "by" if kind == "cover" else "cta-s"
        content = (
            f'<div class="fill">'
            f'<p class="{title_cls} hand">{s["title"]}</p>'
            f'<p class="{by_cls} hand">{s["byline"]}</p>'
            f"</div>"
        )
        rail_html = ""
    else:
        fig = arcs("br", BRASS, 0.95, 0.33)
        items = []
        for b in s["bullets"]:
            text, cls = (b, "") if isinstance(b, str) else b
            items.append(f'<li class="{cls}">{text}</li>')
        content = (
            f'<div class="eyebrow hand">{s["numeral"]}</div>'
            f'<h3 class="h hand">{s["title"]}</h3>'
            f'<ul>{"".join(items)}</ul>'
        )
        rail_html = rail(s["rail"])

    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{
  font-family:'Hand';
  src:url(data:font/ttf;base64,{font_b64}) format('truetype');
  font-display:block;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{
  position:relative;background:{body_bg};
  padding:110px 96px 140px;display:flex;flex-direction:column;
  justify-content:{"flex-start" if is_hero else "center"};isolation:isolate;
  font-family:ui-sans-serif,system-ui,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif;
  -webkit-font-smoothing:antialiased;
}}
body::before{{content:"";position:absolute;inset:0;z-index:0;
  background-image:radial-gradient({ASH} 2.1px,transparent 2.1px);
  background-size:34px 34px;opacity:.10}}
.fig{{position:absolute;inset:0;z-index:1;pointer-events:none}}
body > *:not(.fig):not(.mark):not(.rail):not(.num){{position:relative;z-index:3}}
.mark{{position:absolute;z-index:2;opacity:.75}}
.mark.tl{{top:52px;left:52px;width:46px;height:46px;
  border-top:3px solid {BRASS};border-left:3px solid {BRASS}}}
.mark.br{{bottom:52px;right:52px;width:46px;height:46px;
  border-bottom:3px solid {BRASS};border-right:3px solid {BRASS}}}
.rail{{position:absolute;z-index:2;right:62px;top:50%;transform:translateY(-50%);
  display:flex;flex-direction:column;gap:20px}}
.rail i{{display:block;width:24px;height:3px;background:{ASH_L}}}
.rail i.on{{width:54px;background:{CRIM}}}
.num{{position:absolute;z-index:3;left:96px;bottom:56px;font-size:46px;
  line-height:1;color:{ASH_L}}}
.hand{{font-family:'Hand',ui-sans-serif,system-ui,sans-serif}}
.fill{{margin-top:auto;margin-bottom:26px}}
.focal{{font-size:172px;line-height:1.02;color:{INK}}}
.cta{{font-size:136px;line-height:1.04;color:{INK}}}
.h{{font-size:124px;line-height:1.06;color:{INK}}}
.by{{margin-top:40px;font-size:56px;line-height:1.15;color:{BRASS}}}
.cta-s{{margin-top:38px;font-size:54px;line-height:1.15;color:{ICE}}}
.eyebrow{{font-size:96px;line-height:1;color:{CRIM};margin-bottom:26px}}
ul{{list-style:none;margin-top:60px}}
li{{font-size:47px;line-height:1.36;color:{ASH};font-weight:400;
  padding-left:52px;position:relative;margin-bottom:36px}}
li::before{{content:"";position:absolute;left:0;top:25px;width:22px;height:4px;
  background:{BRASS_L}}}
li.key{{color:{ICE};font-weight:650}}
li.key::before{{background:{ICE};width:32px;height:6px;top:24px}}
</style></head><body>
{fig}<span class="mark tl"></span><span class="mark br"></span>{rail_html}
{content}
<span class="num hand">{idx:02d}</span>
</body></html>"""


def main() -> int:
    if not FONT.exists():
        print(f"font not found: {FONT}", file=sys.stderr)
        return 1
    OUT.mkdir(exist_ok=True)
    font_b64 = base64.b64encode(FONT.read_bytes()).decode()

    pngs = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        for i, s in enumerate(SLIDES, start=1):
            page.set_content(slide_html(s, i, font_b64), wait_until="load")
            page.evaluate("document.fonts.ready")
            out = OUT / f"slide-{i:02d}.png"
            page.screenshot(path=str(out), clip={"x": 0, "y": 0, "width": W, "height": H})
            pngs.append(out)
            print(f"  rendered {out.name}")
        browser.close()

    imgs = [Image.open(p).convert("RGB") for p in pngs]
    pdf = OUT / "gtm-engineer-roles.pdf"
    imgs[0].save(pdf, save_all=True, append_images=imgs[1:], resolution=96.0)
    (OUT / "caption.txt").write_text(CAPTION, encoding="utf-8")

    size_kb = pdf.stat().st_size / 1024
    print(f"\n  {pdf.name}  {len(imgs)} pages  {size_kb:.0f} KB")
    print(f"  caption.txt  {len(CAPTION)} characters")
    for im in imgs:
        assert im.size == (W, H), f"wrong size: {im.size}"
    print(f"  all pages {W}x{H} (4:5)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
