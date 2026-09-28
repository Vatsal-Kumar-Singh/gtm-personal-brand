"""Drawings for the machinery — the things this account actually builds.

`catalogue.py` grew around posts 3 to 6 and stops where they stop. These are
drawn against the rest of `kb/08-content-calendar.md`, so the next fifteen weeks
do not each start with "there is no doodle for this".

No `figure=` on any of them: these are not register figures, they are apparatus.
A figure borrows meaning the reader already owns; apparatus has to earn its
meaning on the slide, which is why every one of these is drawn as the *decision*
rather than the object. A DNS record is a settings screen. Three plates the
envelope has to pass before anyone reads it is an argument.
"""
from __future__ import annotations

import math

from . import ACCENT, INK, PAPER, doodle, svg
from .catalogue import _body, _head


def _box(x, y, w, h, r=6, sw=5):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'stroke-width="{sw}"/>')


def _lines(x, y, w, n=3, gap=16, sw=3):
    return "".join(f'<path d="M{x} {y + i * gap} L{x + w - (i % 2) * 18} '
                   f'{y + i * gap}" stroke-width="{sw}"/>' for i in range(n))


def _txt(x, y, s, size=20, anchor="middle", fill=INK):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" '
            f'stroke="none" text-anchor="{anchor}">{s}</text>')


# --- week 2: the marketing foundations -------------------------------------

@doodle("car_trade_in",
        "Which car were you driving before? The answer is the whole qualification.",
        ("object", "signal"), ratio=0.60)
def car_trade_in(w=380):
    car = ('<path d="M60 250 L84 196 q6 -14 22 -14 L246 182 q16 0 24 14 L296 250"/>'
           '<path d="M50 250 L306 250 L306 286 L50 286 Z" rx="8"/>'
           '<path d="M140 184 L140 246 M212 182 L212 246" stroke-width="3"/>'
           '<circle cx="104" cy="288" r="22"/><circle cx="254" cy="288" r="22"/>')
    q = _txt(352, 216, "?", 84)
    return svg(car + q + '<path d="M30 310 L370 310" stroke-width="4"/>',
               w, 0.60, "4 145 391 191")


@doodle("two_ads_one_shape",
        "One ad. Whether it is lead gen or demand creation is decided downstream.",
        ("diagram", "signal"), ratio=0.62)
def two_ads_one_shape(w=440):
    ad = _box(60, 130, 150, 120) + _lines(84, 168, 100, 3, 22)
    forks = ('<path d="M214 168 L300 128 M214 212 L300 252" stroke-width="5"/>'
             '<path d="M286 122 L302 128 L292 142 M286 258 L302 252 L292 238" '
             'stroke-width="4"/>')
    a = _box(306, 90, 122, 76) + _lines(324, 118, 82, 2, 20)
    b = _box(306, 214, 122, 76) + _lines(324, 242, 82, 2, 20)
    return svg(ad + forks + a + b, w, 0.62, "40 70 420 260")


@doodle("intent_ladder",
        "Three rungs of buying intent, with the same topic sitting on all of them.",
        ("diagram", "data"), ratio=0.78, accent=True)
def intent_ladder(w=340):
    rungs = "".join(_box(70 + i * 22, 250 - i * 74, 220 - i * 44, 54)
                    for i in range(3))
    same = "".join(f'<circle cx="{180}" cy="{274 - i * 74}" r="9" '
                   f'fill="{ACCENT}" stroke="none"/>' for i in range(3))
    arrow = ('<path d="M316 266 L316 96" stroke-width="5"/>'
             '<path d="M306 112 L316 92 L326 112" stroke-width="5"/>')
    return svg(rungs + same + arrow, w, 0.78, "42 70 317 247")


@doodle("three_hats",
        "The same person, wearing the ICP, the seller and the builder in turn.",
        ("person", "diagram"), ratio=0.60)
def three_hats(w=420):
    def fig(x, hat):
        return (_head(x, 170, 26, "ok")
                + f'<path d="M{x} 196 L{x} 252 M{x} 208 L{x - 30} 232 '
                  f'M{x} 208 L{x + 30} 232 M{x} 252 L{x - 20} 300 '
                  f'M{x} 252 L{x + 20} 300"/>' + hat)
    cap = '<path d="M86 142 q30 -26 60 0 L150 142 L82 142 Z"/>'
    tie = '<path d="M212 136 L236 122 L260 136 L246 150 Z"/>'
    goggles = ('<path d="M336 136 L390 136" stroke-width="5"/>'
               '<circle cx="348" cy="146" r="10"/><circle cx="378" cy="146" r="10"/>')
    return svg(fig(116, cap) + fig(236, tie) + fig(362, goggles),
               w, 0.60, "58 108 364 218")


# --- weeks 3-4: building, then measuring -----------------------------------

@doodle("no_evals",
        "Shipped. The box where the tests would have gone is empty.",
        ("diagram", "failure"), ratio=0.70, accent=True)
def no_evals(w=340):
    built = _box(60, 96, 130, 110) + _lines(82, 132, 86, 3, 22)
    tests = (f'<rect x="230" y="96" width="130" height="110" rx="6" '
             f'stroke-width="5" stroke-dasharray="12 10"/>')
    shipped = ('<path d="M70 268 L180 268 M162 254 L182 268 L162 282" '
               'stroke-width="5"/>')
    return svg(built + tests + shipped
               + _txt(295, 162, "—", 46, fill=ACCENT), w, 0.70, "40 70 340 238")


@doodle("holdout_slice",
        "A set with a slice kept back, so the score means something.",
        ("data", "diagram"), ratio=0.56, accent=True)
def holdout_slice(w=420):
    cells = "".join(f'<rect x="{60 + (i % 8) * 44}" y="{120 + (i // 8) * 44}" '
                    f'width="40" height="40" stroke-width="4"/>' for i in range(24))
    held = "".join(f'<rect x="{60 + 6 * 44}" y="{120 + r * 44}" width="84" '
                   f'height="40" stroke="{ACCENT}" stroke-width="5"/>'
                   for r in range(3))
    return svg(cells + held, w, 0.56, "40 90 400 224")


@doodle("regex_vs_annotation",
        "Everyone parses the answer text. The citations are in the other block.",
        ("diagram", "signal", "failure"), ratio=0.66, accent=True)
def regex_vs_annotation(w=440):
    answer = _box(60, 110, 160, 150) + _lines(84, 146, 110, 5, 22)
    hook = ('<path d="M120 236 q30 26 62 -6" stroke-width="4" '
            'stroke-dasharray="9 8"/>')
    block = (f'<rect x="280" y="110" width="150" height="150" rx="6" '
             f'stroke="{ACCENT}" stroke-width="5"/>'
             + "".join(f'<path d="M300 {148 + i * 26} L406 {148 + i * 26}" '
                       f'stroke="{ACCENT}" stroke-width="4"/>' for i in range(4)))
    arrow = ('<path d="M228 184 L272 184" stroke-width="5"/>'
             '<path d="M260 172 L276 184 L260 196" stroke-width="5"/>')
    return svg(answer + hook + arrow + block, w, 0.66, "40 90 420 200")


@doodle("five_runs",
        "One run is an anecdote. The spread across five is the finding.",
        ("data", "diagram"), ratio=0.56, accent=True)
def five_runs(w=440):
    one = f'<circle cx="100" cy="190" r="16" fill="{INK}" stroke="none"/>'
    bar = '<path d="M60 250 L160 250" stroke-width="4"/>'
    spread = "".join(f'<circle cx="{270 + i * 38}" cy="{y}" r="16" '
                     f'fill="{INK}" stroke="none"/>'
                     for i, y in enumerate((150, 210, 176, 232, 166)))
    rng = (f'<path d="M262 258 L448 258" stroke-width="4"/>'
           f'<path d="M262 132 L262 258 M448 132 L448 258" stroke="{ACCENT}" '
           f'stroke-width="4" stroke-dasharray="10 8"/>')
    return svg(one + bar + spread + rng, w, 0.56, "40 110 430 180")


@doodle("robots_gate",
        "Two crawlers let through the gate on purpose, everything else stopped.",
        ("diagram", "signal"), ratio=0.68, accent=True)
def robots_gate(w=400):
    def bot(x, y, s=1.0):
        r = 22 * s
        return (f'<rect x="{x - r}" y="{y - r}" width="{2 * r}" height="{2 * r}" '
                f'rx="{6 * s}" stroke-width="4"/>'
                f'<circle cx="{x - r / 2.4}" cy="{y - 2}" r="{4 * s}" fill="{INK}" '
                f'stroke="none"/>'
                f'<circle cx="{x + r / 2.4}" cy="{y - 2}" r="{4 * s}" fill="{INK}" '
                f'stroke="none"/>'
                f'<path d="M{x} {y - r} L{x} {y - r - 12 * s}" stroke-width="3"/>')
    gate = ('<path d="M196 90 L196 300 M258 90 L258 300" stroke-width="6"/>'
            '<path d="M196 150 L258 150 M196 240 L258 240" stroke-width="3"/>')
    through = bot(140, 150) + bot(140, 240)
    blocked = (bot(80, 322, 0.8) + bot(146, 330, 0.8) + bot(210, 340, 0.8)
               + f'<path d="M56 300 L250 300" stroke="{ACCENT}" stroke-width="6"/>')
    return svg(gate + through + blocked, w, 0.68, "39 70 341 301")


@doodle("cost_meter",
        "A meter reading cents, on a job the market prices in hundreds.",
        ("data", "object"), ratio=0.70, accent=True)
def cost_meter(w=320):
    body = _box(70, 110, 190, 150)
    window = _box(94, 128, 142, 52, 4, 4)
    # The readout used to sit on top of the dial arc. Number above, dial below.
    dial = (f'<path d="M112 248 a54 54 0 0 1 108 0" stroke-width="4"/>'
            f'<path d="M166 248 L128 220" stroke="{ACCENT}" stroke-width="5"/>'
            f'<circle cx="166" cy="248" r="6" fill="{INK}" stroke="none"/>')
    return svg(body + window + dial + _txt(165, 167, "$0.15", 32),
               w, 0.70, "50 90 230 200")


# --- weeks 5-6: signal and the motion that closed --------------------------

@doodle("bulk_file",
        "The state publishes the whole file. Everyone is still writing a scraper.",
        ("object", "signal"), ratio=0.62, accent=True)
def bulk_file(w=420):
    disk = (_box(60, 116, 140, 160)
            + '<path d="M84 116 L84 168 L176 168 L176 116" stroke-width="4"/>'
            + _box(92, 200, 116, 60, 3, 4))
    arrow = (f'<path d="M130 292 L130 330" stroke="{ACCENT}" stroke-width="6"/>'
             f'<path d="M112 314 L130 334 L148 314" stroke="{ACCENT}" '
             f'stroke-width="6"/>')
    queue = "".join(f'<rect x="{270 + (i % 3) * 52}" y="{120 + (i // 3) * 52}" '
                    f'width="40" height="40" rx="4" stroke-width="4" '
                    f'stroke-dasharray="8 7"/>' for i in range(9))
    spinner = '<path d="M336 302 a26 26 0 1 1 26 -26" stroke-width="4"/>'
    return svg(disk + arrow + queue + spinner, w, 0.62, "39 99 403 252")


@doodle("blocked_scraper",
        "The page loads for a person and not for the thing you wrote.",
        ("diagram", "failure", "signal"), ratio=0.70, accent=True)
def blocked_scraper(w=380):
    page = _box(200, 100, 160, 200) + _lines(224, 140, 110, 5, 26)
    wall = (f'<path d="M170 88 L170 312" stroke="{ACCENT}" stroke-width="7"/>'
            + "".join(f'<path d="M158 {110 + i * 40} L182 {134 + i * 40}" '
                      f'stroke="{ACCENT}" stroke-width="4"/>' for i in range(5)))
    bot = (_box(50, 170, 74, 66, 8)
           + f'<circle cx="72" cy="198" r="6" fill="{INK}" stroke="none"/>'
           + f'<circle cx="102" cy="198" r="6" fill="{INK}" stroke="none"/>'
           + '<path d="M66 220 L108 220" stroke-width="4"/>'
           + '<path d="M87 170 L87 152" stroke-width="3"/>')
    return svg(bot + wall + page, w, 0.70, "23 71 372 261")


@doodle("state_grid",
        "Compared inside each state only. Fifty small problems, not one big one.",
        ("diagram", "data"), ratio=0.64, accent=True)
def state_grid(w=420):
    cells = "".join(_box(60 + c * 90, 110 + r * 78, 76, 64, 4, 4)
                    for r in range(3) for c in range(4))
    dots = "".join(f'<circle cx="{78 + c * 90 + (i * 18)}" cy="{142 + r * 78}" '
                   f'r="7" fill="{INK}" stroke="none"/>'
                   for r in range(3) for c in range(4) for i in range(2))
    crossings = "".join(f'<path d="M{146 + c * 90} {142 + r * 78} '
                        f'L{150 + c * 90 + 76} {142 + (r + 1) * 78}" '
                        f'stroke="{ACCENT}" stroke-width="3" '
                        f'stroke-dasharray="8 8"/>' for r in (0,) for c in (1,))
    return svg(cells + dots + crossings, w, 0.64, "40 90 400 256")


@doodle("dns_plates",
        "Three records the mail has to clear before anyone decides to read it.",
        ("diagram", "signal"), ratio=0.58)
def dns_plates(w=440):
    plates = "".join(f'<path d="M{110 + i * 84} 120 L{110 + i * 84} 276" '
                     f'stroke-width="6"/>'
                     f'<circle cx="{110 + i * 84}" cy="198" r="26" '
                     f'stroke-width="4"/>' for i in range(3))
    env = ('<path d="M336 170 L436 170 L436 232 L336 232 Z"/>'
           '<path d="M336 170 L386 208 L436 170" stroke-width="4"/>')
    fly = '<path d="M60 198 L96 198" stroke-width="5" stroke-dasharray="10 8"/>'
    return svg(fly + plates + env, w, 0.58, "40 100 420 244")


@doodle("job_posting",
        "A role opened. That is a budget decision someone already made.",
        ("object", "signal"), ratio=0.82, accent=True)
def job_posting(w=300):
    board = _box(60, 90, 200, 240)
    pin = f'<circle cx="160" cy="112" r="10" fill="{ACCENT}" stroke="none"/>'
    head = f'<path d="M90 156 L230 156" stroke="{ACCENT}" stroke-width="6"/>'
    body = _lines(90, 190, 140, 5, 28)
    return svg(board + pin + head + body, w, 0.82, "40 70 240 280")


@doodle("known_visitor",
        "Already in the CRM, and back on the pricing page. Not a new lead.",
        ("diagram", "signal"), ratio=0.62, accent=True)
def known_visitor(w=420):
    crm = _box(60, 120, 150, 170) + _lines(84, 156, 100, 4, 28)
    match = (f'<circle cx="134" cy="184" r="16" stroke="{ACCENT}" stroke-width="5"/>')
    door = ('<path d="M300 110 L300 300 L420 300 L420 110 Z" stroke-width="5"/>'
            f'<circle cx="316" cy="208" r="6" fill="{INK}" stroke="none"/>')
    person = (_head(258, 176, 18, "ok")
              + '<path d="M258 194 L258 240 M258 202 L286 216 M258 240 L246 286 '
                'M258 240 L272 286" stroke-width="4"/>')
    back = (f'<path d="M218 150 q34 -34 66 -6" stroke="{ACCENT}" stroke-width="4" '
            f'stroke-dasharray="9 8"/>')
    return svg(crm + match + back + person + door, w, 0.62, "40 90 400 248")


# --- weeks 7-8: orchestration and judgement --------------------------------

@doodle("dedup_order",
        "The same two steps in the other order, and the duplicates survive.",
        ("diagram", "data", "failure"), ratio=0.60, accent=True)
def dedup_order(w=440):
    def row(y, labels, ok):
        boxes = "".join(_box(70 + i * 120, y, 96, 58, 6, 4) for i in range(2))
        arrow = ('<path d="M172 {y} L186 {y}" stroke-width="4"/>'
                 .replace("{y}", str(y + 29)))
        out = (f'<circle cx="360" cy="{y + 29}" r="20" '
               f'stroke="{ACCENT if not ok else INK}" stroke-width="5"/>')
        dup = "" if ok else (f'<circle cx="392" cy="{y + 29}" r="20" '
                             f'stroke="{ACCENT}" stroke-width="5"/>')
        link = f'<path d="M312 {y + 29} L336 {y + 29}" stroke-width="4"/>'
        return boxes + arrow + link + out + dup
    return svg(row(110, "ab", True) + row(228, "ba", False),
               w, 0.60, "50 90 410 246")


@doodle("four_specialists",
        "Four that each do one thing, against one that claims to do all four.",
        ("diagram", "person"), ratio=0.58)
def four_specialists(w=460):
    small = "".join(_box(60 + i * 62, 170, 48, 48, 8, 4)
                    + f'<circle cx="{76 + i * 62}" cy="190" r="4" fill="{INK}" '
                      f'stroke="none"/>'
                    + f'<circle cx="{92 + i * 62}" cy="190" r="4" fill="{INK}" '
                      f'stroke="none"/>'
                    + f'<path d="M{72 + i * 62} 206 L{96 + i * 62} 206" '
                      f'stroke-width="3"/>' for i in range(4))
    big = (_box(340, 116, 150, 156, 12)
           + f'<circle cx="382" cy="176" r="8" fill="{INK}" stroke="none"/>'
           + f'<circle cx="446" cy="176" r="8" fill="{INK}" stroke="none"/>'
           + '<path d="M372 226 q42 26 84 0" stroke-width="4"/>')
    vs = '<path d="M310 194 L326 194" stroke-width="5"/>'
    return svg(small + vs + big, w, 0.58, "40 97 468 204")


@doodle("silent_failure",
        "A hole in the pipe and no alarm anywhere on the board.",
        ("diagram", "failure"), ratio=0.60, accent=True)
def silent_failure(w=440):
    pipe = ('<path d="M60 170 L400 170 M60 232 L236 232 M300 232 L400 232" '
            'stroke-width="6"/>')
    hole = (f'<path d="M236 232 q32 30 64 0" stroke="{ACCENT}" stroke-width="5" '
            f'stroke-dasharray="10 8"/>')
    drip = "".join(f'<circle cx="{252 + i * 18}" cy="{278 + i * 16}" r="6" '
                   f'fill="{ACCENT}" stroke="none"/>' for i in range(3))
    alarm = ('<circle cx="374" cy="306" r="30" stroke-width="5"/>'
             '<path d="M374 306 L374 284" stroke-width="4"/>')
    quiet = f'<path d="M352 328 L396 284" stroke="{ACCENT}" stroke-width="5"/>'
    return svg(pipe + hole + drip + alarm + quiet, w, 0.60, "40 140 400 240")


@doodle("approval_tiers",
        "Three tiers of automation, sorted by who has to sign it off.",
        ("diagram", "signal"), ratio=0.72, accent=True)
def approval_tiers(w=360):
    tiers = "".join(_box(70, 110 + i * 84, 220, 64) for i in range(3))
    sigs = "".join(f'<path d="M{212} {156 + i * 84} q16 -16 30 0 q14 16 28 -6" '
                   f'stroke-width="4" stroke="{ACCENT if i == 2 else INK}"/>'
                   for i in range(3))
    who = "".join(f'<circle cx="112" cy="{142 + i * 84}" r="16"/>'
                  f'<path d="M112 158 L112 {174 + i * 84 - 158 + 158}" '
                  f'stroke-width="3"/>'.replace("174", str(172 + i * 84))
                  for i in range(3))
    return svg(tiers + who + sigs, w, 0.72, "50 90 260 268")


@doodle("cpa_compare",
        "The market nobody checked, at a fraction of the cost per acquisition.",
        ("data", "diagram"), ratio=0.64, accent=True)
def cpa_compare(w=380):
    base = '<path d="M70 290 L340 290" stroke-width="5"/>'
    big = _box(100, 110, 74, 180, 4)
    small = (f'<rect x="240" y="244" width="74" height="46" rx="4" '
             f'stroke="{ACCENT}" stroke-width="5"/>')
    gap = (f'<path d="M188 120 L226 120 M188 254 L226 254" stroke-width="3" '
           f'stroke-dasharray="8 7"/>')
    return svg(base + big + small + gap, w, 0.64, "50 90 320 224")


@doodle("bespoke_demo",
        "A demo built around their workflow, not yours. One prospect, one build.",
        ("object", "signal"), ratio=0.66, accent=True)
def bespoke_demo(w=400):
    screen = _box(70, 100, 230, 160) + _lines(96, 140, 160, 4, 28)
    stand = ('<path d="M160 260 L160 288 M120 290 L250 290" stroke-width="5"/>')
    person = (_head(350, 148, 22, "happy")
              + '<path d="M350 170 L350 224 M350 182 L316 198 M350 224 L334 274 '
                'M350 224 L366 274" stroke-width="4"/>')
    tie = (f'<path d="M306 168 q-14 -22 6 -34" stroke="{ACCENT}" stroke-width="4" '
           f'stroke-dasharray="8 7"/>')
    return svg(screen + stand + tie + person, w, 0.66, "50 80 340 224")


@doodle("spreadsheet",
        "The incumbent. It has never discounted and never lost a deal.",
        ("object", "failure", "signal"), ratio=0.72)
def spreadsheet(w=360):
    grid = (_box(60, 100, 240, 200)
            + "".join(f'<path d="M60 {138 + r * 40} L300 {138 + r * 40}" '
                      f'stroke-width="3"/>' for r in range(4))
            + "".join(f'<path d="M{60 + c * 60} 100 L{60 + c * 60} 300" '
                      f'stroke-width="3"/>' for c in range(1, 4)))
    scrawl = "".join(f'<path d="M{72 + c * 60} {124 + r * 40} '
                     f'l{28 + (r * 7) % 17} 0" stroke-width="3" opacity=".7"/>'
                     for r in range(5) for c in range(4) if (r + c) % 3)
    return svg(grid + scrawl, w, 0.72, "40 80 280 240")


@doodle("ad_poster",
        "One ad in a frame. Deliberately unremarkable, because it is not the "
        "variable.",
        ("object", "diagram"), ratio=1.18)
def ad_poster(w=230):
    frame = _box(60, 60, 200, 250, 6, 6)
    tin = ('<path d="M108 178 L212 178 L206 264 L114 264 Z"/>'
           '<path d="M102 162 L218 162 L218 180 L102 180 Z"/>'
           '<path d="M130 208 L190 208 M130 232 L176 232" stroke-width="4"/>')
    line = '<path d="M92 292 L228 292" stroke-width="4"/>'
    return svg(frame + tin + line, w, 1.18, "40 40 240 290")
