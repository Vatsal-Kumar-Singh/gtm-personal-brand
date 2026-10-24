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
from .catalogue import _barb, _body, _head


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
        ("object", "signal"), ratio=0.49)
def car_trade_in(w=380):
    car = ('<path d="M60 250 L84 196 q6 -14 22 -14 L246 182 q16 0 24 14 L296 250"/>'
           '<path d="M50 250 L306 250 L306 286 L50 286 Z" rx="8"/>'
           '<path d="M140 184 L140 246 M212 182 L212 246" stroke-width="3"/>'
           '<circle cx="104" cy="288" r="22"/><circle cx="254" cy="288" r="22"/>')
    q = _txt(352, 216, "?", 84)
    return svg(car + q + '<path d="M30 310 L370 310" stroke-width="4"/>',
               w, 0.60, "3 144 392 192")


@doodle("two_ads_one_shape",
        "The same card twice. The top one carries one line and a button and "
        "its arrow lands in a box of tally marks; the bottom one carries two "
        "lines and a question mark and its arrow lands in a box with a face "
        "in it. Same outline both times. Only the writing moved.",
        ("diagram", "signal"), ratio=0.66)
def two_ads_one_shape(w=440):
    """Two rejections deep. The first drew all three cards with the same two
    squiggles, so the ONE thing the post turns on — the sentence — was identical
    on both outputs. The second fixed the writing but left the destinations as
    two more ad cards, which says one document becomes two documents: a
    duplication diagram, the opposite of "same jar, different sentence".

    So the destinations are now the JOBS, drawn with the marks slide 10 already
    uses for them — a tally you can count, and a person who now knows. The card
    outline is byte-identical in both rows and only the writing changes, which
    is the delta device: what moved is the sentence, and the sentence is the
    argument.
    """
    return svg(_offer_card(60, 56) + _problem_card(60, 194)
               + _tally_box(300, 50) + _face_box(300, 188)
               + '<path d="M214 100 L296 96" stroke-width="5"/>'
               + _barb(298, 96, 82, -4)
               + '<path d="M214 238 L296 234" stroke-width="5"/>'
               + _barb(298, 234, 82, -4),
               w, 0.66, "39 30 413 272")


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
    return svg(rungs + same + arrow, w, 0.78, "40 70 320 249")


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
               w, 0.60, "55 104 371 222")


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
        ("diagram", "signal", "failure"), ratio=0.476, accent=True)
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
        ("data", "diagram"), ratio=0.419, accent=True)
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
        ("diagram", "signal"), ratio=0.883, accent=True)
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
    return svg(gate + through + blocked, w, 0.68, "38 70 342 302")


@doodle("cost_meter",
        "A meter reading cents, on a job the market prices in hundreds.",
        ("data", "object"), ratio=0.87, accent=True)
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
    return svg(disk + arrow + queue + spinner, w, 0.62, "37 98 405 254")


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
        ("object", "signal"), ratio=1.167, accent=True)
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
        ("diagram", "person"), ratio=0.436)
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
    return svg(small + vs + big, w, 0.58, "38 95 472 206")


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
        ("diagram", "signal"), ratio=1.031, accent=True)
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
        ("data", "diagram"), ratio=0.7, accent=True)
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
    return svg(screen + stand + tie + person, w, 0.66, "49 78 348 230")


@doodle("spreadsheet",
        "The incumbent. It has never discounted and never lost a deal.",
        ("object", "failure", "signal"), ratio=0.857)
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
        ("object", "diagram"), ratio=1.208)
def ad_poster(w=230):
    frame = _box(60, 60, 200, 250, 6, 6)
    tin = ('<path d="M108 178 L212 178 L206 264 L114 264 Z"/>'
           '<path d="M102 162 L218 162 L218 180 L102 180 Z"/>'
           '<path d="M130 208 L190 208 M130 232 L176 232" stroke-width="4"/>')
    line = '<path d="M92 292 L228 292" stroke-width="4"/>'
    return svg(frame + tin + line, w, 1.18, "40 40 240 290")


@doodle("arguing_over_channel",
        "Two people with open mouths on either side of a two-armed signpost, "
        "standing on a ground line with the signpost planted in it. Each has "
        "a speech balloon holding the same two lines of writing, and those "
        "same two lines are written a third time on a card lying face up in "
        "front of them, turned over to lie flat with the card. One mark, "
        "three places.",
        ("scene", "person", "failure", "diagram"), ratio=0.92)
def arguing_over_channel(w=440):
    """Three rejections. Round one: it traced its own heading, so a figure was
    cut. Round two: the heading said "Two teams" and one person was drawn. Round
    three found the real hole — nothing on the page depicted ARGUING. Two
    figures with flat neutral mouths standing near a signpost is two people
    waiting for a bus, and the depicts was asserting an action that had no mark.

    So the argument is drawn: open mouths, and a balloon each. The two balloons
    carry the SAME two rules, and so does the card on the ground — one mark,
    three places, which is what makes the scene a dispute about a specific
    thing rather than two people gesturing. The raised arms now stop a stroke
    width short of the signboards and the legs end above the card instead of
    disappearing behind it.

    Round four, all three found by measurement. (1) "All three marks are
    identical" was false by four units — the balloons took the defaults 132/104
    and the card passed 128/100. The width arguments are gone, so there is now
    literally one set of numbers and the mark cannot drift again. (2) The card
    is a quadrilateral tilted -2.8 degrees and the writing on it was level, so
    it floated above the card rather than lying on it; `rot` turns the mark
    with the card, and rotation preserves every length. (3) The feet ended at
    y=306 and the ground line was at y=418, so both figures hung 112 units over
    the floor and the signpost was planted in nothing. Feet, post base and
    ground line now meet at y=324; the card lies in front of that line, which
    is what puts it on the floor between them instead of in mid-air.
    """
    def two_rules(x, y, rot=0):
        """THE mark. One definition, three places: both balloons and the card.
        No width arguments — the whole point is that it is the same mark, and
        the one time they were parameterised the card drifted four units narrow
        and nobody saw it for two rounds. `rot` only lays it flat on the tilted
        card."""
        d = (f'<path d="M{x} {y} L{x + 132} {y} '
             f'M{x} {y + 24} L{x + 104} {y + 24}" stroke-width="4"/>')
        return f'<g transform="rotate({rot} {x} {y})">{d}</g>' if rot else d

    def balloon(x, tail):
        return (f'<rect x="{x}" y="10" width="180" height="84" rx="14" '
                f'stroke-width="5"/>{tail}' + two_rules(x + 26, 46))

    def fig(x, s):
        return (_head(x, 134, 26, "none")
                + f'<ellipse cx="{x}" cy="150" rx="7" ry="8" stroke-width="3"/>'
                + f'<path d="M{x} 160 L{x} 244 '
                  f'M{x} 176 L{x + 48 * s} 140 '
                  f'M{x} 176 L{x - 28 * s} 212 '
                  f'M{x} 244 L{x - 22} 324 M{x} 244 L{x + 22} 324"/>')

    post = ('<path d="M260 324 L260 196" stroke-width="7"/>'
            '<path d="M260 210 L140 210 L118 230 L140 250 L260 250 Z"/>'
            '<path d="M260 268 L380 268 L402 288 L380 308 L260 308 Z"/>')
    card = ('<path d="M150 356 L392 344 L402 414 L160 426 Z" stroke-width="6"/>'
            + two_rules(186, 380, -2.8))
    # tails point INWARD, across the post, and land beside the head rather than
    # on top of it — a tail dropped onto the skull lands in the three hairs
    return svg(balloon(26, '<path d="M110 94 L132 116 L150 94" stroke-width="5"/>')
               + balloon(274, '<path d="M350 94 L368 116 L390 94" '
                              'stroke-width="5"/>')
               + post + '<path d="M40 324 L480 324" stroke-width="4"/>'
               + fig(90, 1) + fig(430, -1) + card,
               w, 0.92, "2 -12 499 458")


# --- from the creator agent's pass on post 7 -------------------------

def _cracked_floor(x0: int) -> str:
    """The scene both panels share, drawn from the same numbers both times: a
    floor line that runs jagged for a long stretch and then opens into a gap,
    with two lips going down from the gap and a hairline off one of them."""
    return (f'<path d="M{x0 + 10} 228 L{x0 + 48} 228 '
            f'M{x0 + 48} 228 L{x0 + 68} 219 L{x0 + 86} 235 L{x0 + 104} 220 '
            f'L{x0 + 118} 228 '
            f'M{x0 + 178} 228 L{x0 + 258} 228" stroke-width="5"/>'
            f'<path d="M{x0 + 118} 228 L{x0 + 134} 252 L{x0 + 126} 270 '
            f'L{x0 + 140} 292" stroke-width="6"/>'
            f'<path d="M{x0 + 178} 228 L{x0 + 162} 250 L{x0 + 172} 268 '
            f'L{x0 + 156} 290" stroke-width="6"/>'
            f'<path d="M{x0 + 134} 252 L{x0 + 112} 260" stroke-width="3"/>')


def _offer_card(x: int, y: int) -> str:
    """The offer sentence, in the shape `two_ads_one_shape` gives it on the
    cover: one line and a button. Top slot, everywhere in this deck.

    The rule is 108 units, the SAME length as the problem card's first rule —
    the two cards differ in how many lines there are and in what sits under
    them, never in line length. A `depicts` that said "short" versus "longer"
    was measured and failed: both were 108."""
    return (_box(x, y, 150, 92)
            + f'<path d="M{x + 24} {y + 34} L{x + 132} {y + 34}" '
              f'stroke-width="4"/>'
            + _box(x + 24, y + 48, 66, 28, 4, 4))


def _problem_card(x: int, y: int) -> str:
    """The problem sentence: two lines and a question mark. Bottom slot."""
    return (_box(x, y, 150, 92)
            + f'<path d="M{x + 24} {y + 32} L{x + 132} {y + 32} '
              f'M{x + 24} {y + 54} L{x + 112} {y + 54}" stroke-width="4"/>'
            + _txt(x + 130, y + 80, "?", 34))


def _tally_box(x: int, y: int) -> str:
    """Job one: something you can count. Four uprights and the fifth laid
    across them, ending ON the last upright rather than overrunning it."""
    return (_box(x, y, 130, 92)
            + f'<path d="M{x + 24} {y + 30} L{x + 24} {y + 66} '
              f'M{x + 44} {y + 30} L{x + 44} {y + 66} '
              f'M{x + 64} {y + 30} L{x + 64} {y + 66} '
              f'M{x + 84} {y + 30} L{x + 84} {y + 66}" stroke-width="5"/>'
            + f'<path d="M{x + 22} {y + 64} L{x + 86} {y + 32}" '
              f'stroke-width="5"/>')


def _face_box(x: int, y: int) -> str:
    """Job two: a person who now knows the name. Nothing to count in it."""
    return _box(x, y, 130, 92) + _head(x + 65, y + 52, 22)




@doodle("same_crack_now_named",
        "Two panels of the same floor. In both, a black crack runs jagged under "
        "the figure's feet and opens into a gap. On the left the figure's sight "
        "line runs level, straight past it; on the right the same sight line "
        "has dropped into the gap, and a red arrow and the word CRACK sit "
        "beside it. The crack is unchanged between the two panels.",
        ("diagram", "scene", "person", "signal"), ratio=0.52, accent=True)
def same_crack_now_named(w=380):
    """Slide 4, fifth attempt. Four before this drew a vessel spilling something
    and all four failed the same way: a leak depicts "there is a problem", which
    is the word already sitting in the copy line above the drawing, and three
    rounds of trying to encode elapsed time in a static frame produced spill
    that read as coins, cereal and footprints.

    The slide does not claim the problem is OLD. It claims it was never NAMED.
    So the variable is noticing, and noticing needs two states of one scene.
    The crack is generated by `_cracked_floor` from identical numbers in both
    panels — the problem does not change; the sight line moves and a label
    appears. That is precisely and only what demand copy adds.

    Gaze cannot come from the face: `_head` draws two fixed dots and no pupils.
    It comes from a dashed sight line off the head's rim, horizontal on the
    left and angled down onto the crack on the right, backed by the stance —
    mid-stride and smiling on the left, halted and flat-mouthed on the right.

    Red draws no substance anywhere. It is the arrow and the word only, which
    is the annotation role it holds on slides 3 and 10.
    """
    walking = (_head(104, 84, 26)
               + '<path d="M104 110 L104 172"/>'
               + '<path d="M104 128 L78 156 M104 128 L132 152"/>'
               + '<path d="M104 172 L78 228 M104 172 L132 226"/>'
               # the sight line, level, running out over the top of the crack
               + '<path d="M130 80 L290 80" stroke-width="4" '
                 'stroke-dasharray="11 9"/>')
    halted = (_head(412, 102, 26, "flat")
              + '<path d="M394 172 L394 128 L406 120"/>'
              + '<path d="M394 142 L372 178 M394 142 L416 176"/>'
              + '<path d="M394 172 L368 228 M394 172 L422 226"/>'
              # the same sight line, dropped into the crack
              + '<path d="M434 118 L458 222" stroke-width="4" '
                'stroke-dasharray="11 9"/>')
    naming = (f'<path d="M576 160 L500 220" stroke="{ACCENT}" stroke-width="6"/>'
              f'<path d="M506 199 L495 224 L522 218" stroke="{ACCENT}" '
              f'stroke-width="6"/>'
              + _txt(582, 128, "CRACK", 30, anchor="end", fill=ACCENT))
    divider = ('<path d="M320 44 L320 294" stroke-width="3" '
               'stroke-dasharray="10 12"/>')
    return svg(_cracked_floor(40) + walking + divider
               + _cracked_floor(330) + halted + naming,
               w, 0.52, "25 17 591 307")


@doodle("one_row_for_two_ads",
        "Two message cards, one carrying a button and one a question mark, each "
        "with an arrow running into the same row of a report table. That row is "
        "ringed in red, and the only thing written in it is the button.",
        ("diagram", "data", "failure", "signal"), ratio=0.62, accent=True)
def one_row_for_two_ads(w=400):
    """Slide 9. An earlier pass put a red X across the demand card's route into
    the report, and the judge was right that an X on a route says the route was
    CUT — which is omission, and omission is the reading this slide has to
    defeat. The report's fault is not that it drops the demand campaign, it is
    that it writes one card's glyph into a row that two cards fed.

    So both routes are solid and both arrowheads land inside the same row, the
    red is a ring around that row rather than a mark on either route, and the
    row's only content is the button — the top card's own glyph, on a line the
    bottom card also paid for.

    Card order is the deck's: offer on top, problem underneath, matching
    `two_ads_one_shape` on slide 1 and `sentence_lands_on_a_job` on slide 10.
    """
    report = (_box(300, 92, 150, 124, 4)
              + '<path d="M300 124 L450 124" stroke-width="5"/>'
              + '<path d="M300 155 L450 155 M300 186 L450 186" stroke-width="3"/>'
              + '<path d="M390 124 L390 216" stroke-width="3"/>'
              # the row, and the one glyph anybody wrote in it
              + _box(330, 160, 48, 20, 3, 3))
    # Both barbs land INSIDE the ringed band (155-186), one above and one below
    # the button box, 15 units apart. The previous pass cleared the four-stroke
    # snarl by pulling them into separate rows, which cost the drawing its whole
    # claim: two arrows into two different rows argues that the two cards were
    # kept apart, which is the reading this slide exists to defeat. Separation,
    # not separate rows — and a shallower approach so neither shaft crosses the
    # other's barb.
    from_offer = ('<path d="M212 126 L294 160" stroke-width="5"/>'
                  + _barb(300, 163, 82, 34))
    from_problem = ('<path d="M212 208 L294 181" stroke-width="5"/>'
                    + _barb(300, 178, 82, -27))
    credited = (f'<ellipse cx="382" cy="170" rx="76" ry="20" stroke="{ACCENT}" '
                f'stroke-width="6"/>')
    return svg(_offer_card(60, 50) + _problem_card(60, 190) + report
               + from_offer + from_problem + credited,
               w, 0.62, "36 26 456 284")


@doodle("sentence_lands_on_a_job",
        "An ad card carrying one line and a button, with one arrow leaving "
        "it and running into a box of tally marks. Below that box is a second "
        "box with a face in it, which nothing points at.",
        ("diagram", "signal"), ratio=0.61)
def sentence_lands_on_a_job(w=400):
    """The closing card. Two things were wrong with the version before this.

    It was `two_ads_one_shape` with the box contents deleted, so the same mark
    carried two referents across one deck — writing-in-boxes meant "the two
    messages" on slide 1 and empty boxes meant "the two jobs" here. And it put
    a red X through the bottom box, which in this deck's grammar seats the
    demand card; a closing frame that crosses out demand argues against the
    post.

    So: no X, nothing crossed out, and the boxes hold the two jobs' OUTPUTS
    rather than nothing — a tally you can count, and a person who now knows.
    Neither is marked better than the other; the arrow only traces where THIS
    card's sentence, which is an offer sentence, has already sent itself. The
    tally is also how the drawing reaches the second half of the strap: the job
    it landed on is the one that comes with something countable attached.
    """
    lands = '<path d="M212 158 L296 126" stroke-width="5"/>' + _barb(300, 124,
                                                                    84, -34)
    return svg(_offer_card(60, 112) + _tally_box(300, 74) + _face_box(300, 186)
               + lands, w, 0.61, "36 48 420 258")


@doodle("which_car_before",
        "A salesman points at a gleaming showroom car but asks what you were "
        "driving before. The customer, hand to chin, is picturing a battered "
        "one with a dented roof, a hanging bumper and smoke off the back.",
        ("scene", "person", "signal"), ratio=0.605)
def which_car_before(w=640):
    """Post 8. He is selling the car on the left and asking about the one on
    the right, and the one on the right is where the information is.

    The bubble first read "WHAT DO YOU CURRENTLY DRIVE?" — present tense, which
    is the version this post's own copy calls the WEAK one, sitting directly
    under a line calling it weak. Changed on Vatsal's ruling so the drawing
    asks the question the heading asks.

    Both cars are in frame at once, which is the whole argument: the salesman
    is standing next to the car he wants to sell, and the only useful fact in
    the scene is the one the customer has not said out loud yet. The gap
    between the two cars IS the budget, the experience and the urgency — three
    things the post says one question gets you.

    A speech balloon and a thought cloud, not two balloons: the convention
    difference is doing real work here, because the point is that one of these
    was spoken and the other was not. No dashed line anywhere — `_dash` already
    carries eight meanings across this catalogue and a sight line here would be
    a ninth.

    No accent. There is nothing to annotate: neither car is being judged, and
    red on either one would pick a winner the post does not pick.
    """
    GROUND = 372

    # --- the showroom car: low, long, two gleams. Stands on the ground line.
    shine = ('<path d="M344 286 L358 279 M398 300 L412 295" stroke-width="3"/>'
             '<path d="M370 268 L373 276 L381 279 L373 282 L370 290 L367 282 '
             'L359 279 L367 276 Z" stroke-width="2.5"/>')
    showroom = (f'<path d="M190 352 L190 332 L226 300 L336 290 L410 310 '
                f'L460 332 L460 352 Z" fill="{PAPER}"/>'
                '<path d="M240 304 L322 295 L322 320 L218 322 Z" '
                'stroke-width="3"/>'
                '<path d="M332 296 L404 314 L404 320 L332 320 Z" '
                'stroke-width="3"/>'
                + "".join(f'<circle cx="{cx}" cy="352" r="20" fill="{PAPER}"/>'
                          f'<circle cx="{cx}" cy="352" r="7"/>'
                          for cx in (252, 400))
                + shine)

    # --- the salesman. Arms drawn here, not taken from _body: every variant
    # that raises an arm aims it up, and this one has to aim DOWN-RIGHT at the
    # car. `point` sent it at his own speech balloon, which made him look like
    # he was presenting the question rather than the vehicle.
    salesman = (_head(104, 222, 26, "ok")
                + '<path d="M104 248 L104 324"/>'
                + '<path d="M104 324 L78 372 M104 324 L130 372"/>'
                + '<path d="M104 266 L74 300"/>'
                + '<path d="M104 266 L178 292"/>')

    # --- the customer. Hand to the chin is the thinking mark; the arm is drawn
    # here rather than taken from _body because no variant bends at the elbow.
    customer = (_head(536, 222, 26, "flat")
                + '<path d="M536 248 L536 324"/>'
                + '<path d="M536 324 L512 372 M536 324 L560 372"/>'
                + '<path d="M536 266 L504 296"/>'
                # Hand to chin, drawn as upper arm, forearm and a fist. Two
                # earlier versions ran it as one three-point path, and because
                # the far end comes back to within 20 units of the shoulder
                # the stroke closed into a near-triangle and read as a pennant
                # pinned to the torso. Splitting the segments and terminating
                # on a filled knuckle is what makes it a hand instead.
                + '<path d="M536 266 L582 300"/>'
                + '<path d="M582 300 L558 256"/>'
                + f'<circle cx="552" cy="248" r="9" fill="{PAPER}"/>')

    # --- the thought cloud. Scalloped off an ellipse at (488,104); r=55 clears
    # half the longest chord (93.7), so no bump inverts.
    pts = [(618, 104), (580, 148), (488, 166), (396, 148),
           (358, 104), (396, 60), (488, 42), (580, 60)]
    cloud = (f'<path d="M618 104 '
             + " ".join(f"A55 55 0 0 1 {x} {y}" for x, y in pts[1:])
             + f' A55 55 0 0 1 618 104 Z" fill="{PAPER}"/>')
    tails = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{PAPER}"/>'
                    for cx, cy, r in ((572, 200, 7), (592, 180, 11)))

    # --- the old car, inside the cloud. Its own short floor, so nothing in
    # this drawing hangs in the air.
    old = ('<path d="M414 132 L414 108 L436 84 L470 78 L486 92 L516 82 '
           'L540 106 L556 108 L556 132 Z" stroke-width="4"/>'
           '<path d="M446 104 L452 86 M496 88 L508 104" stroke-width="2.5"/>'
           + "".join(f'<circle cx="{cx}" cy="132" r="13" fill="{PAPER}" '
                     f'stroke-width="4"/>' for cx in (436, 538))
           # the bumper hangs off the back; smoke leaves the exhaust
           + '<path d="M556 128 L574 141" stroke-width="4"/>'
           '<path d="M410 120 q-14 -8 -4 -20 q10 -10 -2 -18" stroke-width="3"/>'
           '<path d="M452 102 L461 112 L456 118" stroke-width="2.5"/>'
           '<path d="M410 146 L566 146" stroke-width="4"/>')

    # Three short lines at 38, not two at 28. The card serves this drawing at
    # about 240 device px, where 28pt in a 648-unit box lands at under 11px and
    # the question — the only words in the drawing, and the thing the whole
    # scene exists to ask — is unreadable in the feed.
    # Box sized to the MEASURED text, not an estimated character width: at 38
    # the longest line renders 264 units wide, and the first guess gave it an
    # inner box of 224, so the question hung off both sides of its own balloon.
    ask = (_box(16, 12, 308, 150, 14, 5)
           + f'<path d="M112 162 L130 186 L158 162" fill="{PAPER}"/>'
           + _txt(170, 58, "WHAT WERE", 38)
           + _txt(170, 102, "YOU DRIVING", 38)
           + _txt(170, 146, "BEFORE?", 38))

    return svg(showroom + salesman + customer + cloud + tails + old + ask
               + f'<path d="M16 {GROUND} L624 {GROUND}" stroke-width="4"/>',
               w, 0.605, "-25 -16 686 415")


# --- post 11: the panel with nothing on it -------------------------------

def _panel(hand: bool = False, needles: bool = False) -> str:
    """A running machine whose dials are empty. One definition, two drawings,
    so the only difference between the cover and slide 2 is the hand."""
    case = _box(40, 40, 400, 190, 10, 6)
    # A GAUGE, not a knob. The first version drew a bare circle with three
    # ticks outside the rim and read as something you turn. Two marks fix it:
    # ticks swept round the face in an arc, and a PIVOT dot at the centre.
    # The pivot is the important one — it is the thing a needle would be
    # mounted on, so its presence is what makes the missing needle legible
    # rather than just absent.
    dials = "".join(
        f'<circle cx="{cx}" cy="116" r="46" stroke-width="5"/>'
        + "".join(
            f'<path d="M{cx + 32 * math.cos(math.radians(-168 + i * 26)):.0f} '
            f'{116 + 32 * math.sin(math.radians(-168 + i * 26)):.0f} '
            f'L{cx + 42 * math.cos(math.radians(-168 + i * 26)):.0f} '
            f'{116 + 42 * math.sin(math.radians(-168 + i * 26)):.0f}" '
            f'stroke-width="3"/>' for i in range(7))
        + (f'<path d="M{cx} 116 L{cx + 34 * math.cos(math.radians(a)):.0f} '
           f'{116 + 34 * math.sin(math.radians(a)):.0f}" stroke-width="5"/>'
           if needles else "")
        + f'<circle cx="{cx}" cy="116" r="5" fill="{INK}" stroke="none"/>'
        for cx, a in ((112, -142), (240, -74), (368, -36)))
    lamp = (f'<circle cx="80" cy="196" r="13" fill="{INK}" stroke="none"/>'
            + _txt(170, 204, "RUNNING", 22, anchor="start"))
    arm = ('<path d="M476 48 L404 98" stroke-width="5"/>'
           f'<circle cx="392" cy="107" r="18" fill="{PAPER}" stroke-width="5"/>'
           '<path d="M378 116 L370 124 M390 124 L388 134" stroke-width="3"/>'
           if hand else "")
    return case + dials + lamp + arm


@doodle("panel_no_needles",
        "A machine with its RUNNING lamp lit and three dials that have tick "
        "marks and no needles. Nothing on it can tell you whether it is right.",
        ("object", "diagram", "failure"), ratio=0.56,
        ref="searched 'gauge dial instrument panel doodle line drawing', "
            "2026-10-14. A dial reads as a dial from the circle plus the tick "
            "marks; the needle is what carries the READING. Removing only the "
            "needles leaves an instrument that is unmistakably an instrument "
            "and unmistakably saying nothing, which is the post's whole claim.")
def panel_no_needles(w=460):
    """Same device as `walds_bomber`: the absence is the mark. A blank box
    would read as broken; a dial with ticks and no needle reads as unmeasured,
    which is a different and much more specific accusation."""
    return svg(_panel(False), w, 0.56, "21 20 438 246")


@doodle("panel_last_hand",
        "The same panel, still with no needles, and one hand reaching in to "
        "turn a dial.",
        ("object", "diagram", "failure"), ratio=0.511,
        ref="same reference as panel_no_needles, 2026-10-14; this is that "
            "drawing plus one mark.")
def panel_last_hand(w=460):
    """The delta. Every line is shared with `panel_no_needles` by construction
    — one helper, one boolean — so across the two slides the only thing that
    has changed is that somebody reached in. Which is the post's argument: the
    behaviour is now defined by whoever last touched it, and the instruments
    still say nothing about what they did."""
    return svg(_panel(True), w, 0.511, "15 19 484 247")


@doodle("do_not_touch_sign",
        "A sign taped across a machine reading DO NOT TOUCH. It still runs. "
        "Nobody will go near it.",
        ("object", "marginalia", "failure"), ratio=0.62,
        ref="searched 'do not touch sign doodle taped label line drawing', "
            "2026-10-14. The convention is a rectangular card at a slight "
            "angle with tape at two corners; the tilt and the tape are what "
            "say somebody stuck it on afterwards rather than it being part of "
            "the machine.")
def do_not_touch_sign(w=300):
    """The end state of an unmeasured system: still running, and frozen."""
    card = (f'<g transform="rotate(-4 150 110)">'
            f'<path d="M40 56 L262 50 L266 164 L44 170 Z" fill="{PAPER}" '
            f'stroke-width="5"/>'
            + _txt(152, 100, "DO NOT", 34) + _txt(152, 142, "TOUCH", 34)
            + '</g>')
    tape = (f'<path d="M22 44 L80 34 L86 60 L28 70 Z" fill="{PAPER}" '
            f'stroke-width="3"/>'
            f'<path d="M224 38 L282 48 L276 74 L218 64 Z" fill="{PAPER}" '
            f'stroke-width="3"/>')
    return svg(card + tape, w, 0.62, "10 21 283 176")


@doodle("panel_with_needles",
        "The same panel, same RUNNING lamp, and this time every gauge has a "
        "needle on it. The machine has not changed. It can now be read.",
        ("object", "diagram", "signal"), ratio=0.561,
        ref="same reference as panel_no_needles (searched 'gauge dial "
            "instrument panel doodle', 2026-10-14). This is that drawing plus "
            "three needles, from the same helper.")
def panel_with_needles(w=460):
    """The back half of post 11's delta, six slides and one post later. Drawn
    from the identical `_panel()` helper, so the only marks that differ across
    the two posts are the three needles — which is the whole claim: the system
    was not replaced, it was made legible."""
    return svg(_panel(False, True), w, 0.561, "21 21 438 245")


@doodle("gauge_overconfident",
        "One gauge with its needle well up the dial, and a short red tick "
        "lower down marking where the reading should have been.",
        ("object", "diagram", "failure"), ratio=0.933, accent=True,
        ref="searched 'gauge dial doodle', 2026-10-14, same family as the "
            "panel. The red tick is an annotation ON the dial face it judges, "
            "never a second needle — a red needle would read as a competing "
            "measurement rather than as the truth the first one missed.")
def gauge_overconfident(w=260):
    """Calibration error, drawn. The needle is the confidence the model
    reported; the red tick is what was actually true. The gap between them is
    the number, and nothing else in the frame should distract from it."""
    import math as _m
    cx, cy, r = 130, 150, 92
    face = (f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke-width="6"/>'
            + "".join(f'<path d="M{cx + (r - 16) * _m.cos(_m.radians(-170 + i * 28)):.0f} '
                      f'{cy + (r - 16) * _m.sin(_m.radians(-170 + i * 28)):.0f} '
                      f'L{cx + (r - 2) * _m.cos(_m.radians(-170 + i * 28)):.0f} '
                      f'{cy + (r - 2) * _m.sin(_m.radians(-170 + i * 28)):.0f}" '
                      f'stroke-width="3"/>' for i in range(7)))
    said = (f'<path d="M{cx} {cy} L{cx + 70 * _m.cos(_m.radians(-38)):.0f} '
            f'{cy + 70 * _m.sin(_m.radians(-38)):.0f}" stroke-width="6"/>'
            f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}" stroke="none"/>')
    truth = (f'<path d="M{cx + (r - 24) * _m.cos(_m.radians(-96)):.0f} '
             f'{cy + (r - 24) * _m.sin(_m.radians(-96)):.0f} '
             f'L{cx + (r + 8) * _m.cos(_m.radians(-96)):.0f} '
             f'{cy + (r + 8) * _m.sin(_m.radians(-96)):.0f}" '
             f'stroke="{ACCENT}" stroke-width="6"/>')
    return svg(face + said + truth, w, 0.933, "12 32 238 222")
