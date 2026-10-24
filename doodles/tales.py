"""Nursery rhyme and fairy tale — the cheapest figures in `kb/10`.

Everyone in the room already owns these, in any market, and none needs a gloss.
That is also the risk: a figure this available reads glib if the point under it
is thin. Each drawing here is registered against its `kb/10` entry, so
`doodles.for_figure("humpty")` resolves.

Two of them carry a correction, not just a story — Part IV of the register, and
`tools/lint_draft.py` denies a draft that asserts either popular version:

  * the rhyme never calls Humpty an egg. That is Tenniel's 1871 illustration.
  * Ring a Ring o' Roses is not about the plague. Folklorists reject it.
"""
from __future__ import annotations

from . import ACCENT, INK, PAPER, doodle, svg
from .catalogue import _body, _head
from .machine import _box, _lines, _txt


@doodle("humpty_all_the_kings_men",
        "A wall, a scatter of shell, and a queue of helpers waiting their turn "
        "at something already finished.",
        ("figure", "scene", "failure"), ratio=0.491,
        figure="Humpty Dumpty as an egg")
def humpty_all_the_kings_men(w=440):
    """Resources are the joke, not the fall. The queue is what makes it about
    throwing everything you have at breakage that does not repair."""
    # The wall used to stop at y=260 while the ground line is at 318, so it
    # hung 58 units in the air — the loudest thing in the frame. It now runs
    # down to the floor, and the courses are redistributed over the new height.
    wall = (_box(60, 150, 150, 168, 0, 5)
            + '<path d="M60 206 L210 206 M60 262 L210 262" stroke-width="3"/>'
            + '<path d="M104 150 L104 206 M162 206 L162 262 M124 262 L124 318" '
              'stroke-width="3"/>')
    shell = "".join(f'<path d="M{x} {y} q14 -16 28 0 q-14 10 -28 0 Z"/>'
                    for x, y in ((212, 313), (248, 313), (284, 313), (320, 313)))
    queue = "".join(_head(x, 196, 17, "flat")
                    + f'<path d="M{x} 213 L{x} 262 M{x} 224 L{x - 18} 244 '
                      f'M{x} 224 L{x + 18} 244 M{x} 262 L{x - 13} 318 '
                      f'M{x} 262 L{x + 13} 318" stroke-width="4"/>'
                    for x in (376, 424, 472))
    return svg(wall + shell + queue
               + '<path d="M40 318 L490 318" stroke-width="4"/>',
               w, 0.66, "21 116 488 239")


@doodle("ugly_duckling_wrong_cohort",
        "A swan measured against a row of ducklings, and found short.",
        ("figure", "diagram", "data"), ratio=0.47, accent=True,
        figure="The ugly duckling")
def ugly_duckling_wrong_cohort(w=460):
    """The ICP error drawn: nothing is wrong with the bird, it is filed under
    the wrong heading. The measuring line is what makes it a scoring mistake
    rather than a story about feelings."""
    def duckling(x):
        # The head circle used to cross the body ellipse and close a lens on
        # every bird. A paper knockout puts the head OVER the body, which is
        # the catalogue's own device for one shape sitting on another.
        return (f'<ellipse cx="{x}" cy="262" rx="26" ry="22"/>'
                f'<circle cx="{x + 18}" cy="232" r="15" fill="{PAPER}"/>'
                f'<path d="M{x + 32} 230 L{x + 46} 234 L{x + 32} 238" '
                f'stroke-width="3"/>'
                f'<path d="M{x - 6} 284 L{x - 6} 310 M{x + 10} 284 L{x + 10} 310" '
                f'stroke-width="3"/>')
    # The neck used to stop in mid-air with the eye dot sitting on its last
    # point and the beak floating 12 units clear of it. The neck now runs into
    # a head, and the beak is attached to that head's rim.
    swan = ('<ellipse cx="390" cy="252" rx="46" ry="34"/>'
            '<path d="M424 224 q16 -72 -6 -92 q-20 -18 -34 4" stroke-width="6"/>'
            f'<circle cx="394" cy="134" r="14" fill="{PAPER}"/>'
            '<path d="M381 128 L356 134 L381 140" stroke-width="4"/>'
            '<circle cx="390" cy="130" r="3.5" fill="#111111" stroke="none"/>'
            '<path d="M368 286 L368 310 M410 286 L410 310" stroke-width="4"/>')
    rule = (f'<path d="M60 206 L470 206" stroke="{ACCENT}" stroke-width="5" '
            f'stroke-dasharray="12 10"/>')
    return svg("".join(duckling(x) for x in (96, 180, 264)) + swan + rule
               + '<path d="M40 310 L490 310" stroke-width="4"/>',
               w, 0.60, "17 100 496 233")


@doodle("breadcrumbs_eaten",
        "A trail of crumbs that stops, and the birds that took the rest.",
        ("figure", "scene", "failure", "data"), ratio=0.483,
        figure="Hansel and Gretel's breadcrumbs")
def breadcrumbs_eaten(w=460):
    """Attribution. The path that produced the deal is unrecoverable by the
    time anyone goes looking, and the half that survives is the half nearest
    the end — which is exactly why last click wins."""
    crumbs = "".join(f'<circle cx="{86 + i * 40}" cy="{296 + (i % 2) * 6}" '
                     f'r="{7 - i // 3}" fill="{INK}" stroke="none"/>'
                     for i in range(6))
    gone = "".join(f'<circle cx="{86 + i * 40}" cy="{296 + (i % 2) * 6}" r="5" '
                   f'stroke-width="2" opacity=".3"/>' for i in range(6, 11))
    # Bird 3 used to sit at (410,196), where its right hump ran through the
    # walker's hair and read as a hat brim. Moved left into clear sky.
    birds = "".join(f'<path d="M{x} {y} q14 -14 28 0 q14 -14 28 0" '
                    f'stroke-width="4"/>' for x, y in ((236, 200), (300, 178),
                                                       (360, 150)))
    walker = (_head(452, 214, 22, "flat")
              + '<path d="M452 236 L452 288 M452 248 L422 266 M452 248 L480 266 '
                'M452 288 L434 330 M452 288 L470 330"/>')
    return svg(crumbs + gone + birds + walker
               + '<path d="M40 332 L500 332" stroke-width="4"/>',
               w, 0.56, "19 122 499 241")


@doodle("three_little_pigs_under_load",
        "Three houses of the same shape in straw, sticks and brick. Only the "
        "wind tells them apart.",
        ("figure", "diagram", "failure"), ratio=0.426,
        figure="The three little pigs")
def three_little_pigs_under_load(w=460):
    """Build speed before you know the load. The three roofs are identical on
    purpose: from the outside, before the wind, all three are a house."""
    def house(x, fill):
        body = (f'<path d="M{x} 290 L{x} 196 L{x + 44} 162 L{x + 88} 196 '
                f'L{x + 88} 290 Z"/>')
        return body + fill
    straw = "".join(f'<path d="M{70 + i * 11} 286 L{78 + i * 11} 206" '
                    f'stroke-width="2" opacity=".55"/>' for i in range(8))
    sticks = "".join(f'<path d="M{212 + i * 12} 286 L{212 + i * 12} 206" '
                     f'stroke-width="3" opacity=".7"/>' for i in range(7))
    brick = ("".join(f'<path d="M354 {216 + r * 22} L442 {216 + r * 22}" '
                     f'stroke-width="3"/>' for r in range(3))
             + "".join(f'<path d="M{376 + c * 30} {216 + r * 22} '
                       f'L{376 + c * 30} {238 + r * 22}" stroke-width="3"/>'
                       for r in range(3) for c in range(2)))
    # The lower arc used to end at (112,172), which is 8 units BELOW house 1's
    # roof slope — i.e. inside the building, reading as a chimney. It now stops
    # at x=60, clear of the wall at x=70. The wall feet were at y=280 against a
    # ground line at 290, so all three houses floated 10 units; the walls now
    # run down to the floor.
    wind = ('<path d="M20 150 q40 -12 80 0" stroke-width="4" '
            'stroke-dasharray="11 9"/>'
            '<path d="M20 172 q20 -10 40 0" stroke-width="4" '
            'stroke-dasharray="11 9"/>')
    return svg(wind + house(70, straw) + house(212, sticks) + house(354, brick)
               + '<path d="M20 290 L470 290" stroke-width="4"/>',
               w, 0.58, "-1 124 491 209")


@doodle("rumpelstiltskin_named",
        "A figure that cannot be argued with until the word is written down, "
        "and shrinks once it is.",
        ("figure", "scene", "signal"), ratio=0.458, accent=True,
        figure="Rumpelstiltskin")
def rumpelstiltskin_named(w=460):
    """Demand creation, in the oldest form the register has. The problem does
    not become solvable when it appears — it becomes solvable when it is named.
    Uses the delta device: same figure twice, one word added."""
    # Anchored on the FLOOR, not on a fixed hip height. Both figures used to
    # stop at y=262 against a ground line at 280 and hover 18 units, and the
    # arms started at a y that is inside the head circle, which fused into a
    # bar through the face. Everything now scales off the feet.
    FLOOR = 280

    def imp(x, scale):
        r = int(22 * scale)
        hip = FLOOR - int(50 * scale)
        neck = hip - int(48 * scale)          # chin; top of the torso
        sh = neck + int(12 * scale)           # shoulders, clear of the chin
        arm = sh - int(14 * scale)
        return (_head(x, neck - r, r, "flat")
                + f'<path d="M{x} {neck} L{x} {hip} '
                  f'M{x} {sh} L{x - int(30 * scale)} {arm} '
                  f'M{x} {sh} L{x + int(30 * scale)} {arm} '
                  f'M{x} {hip} L{x - int(22 * scale)} {FLOOR} '
                  f'M{x} {hip} L{x + int(22 * scale)} {FLOOR}" stroke-width="5"/>')
    divider = ('<path d="M250 108 L250 280" stroke-width="3" '
               'stroke-dasharray="12 10"/>')
    named = (f'<path d="M372 174 L410 204" stroke="{ACCENT}" stroke-width="5"/>'
             + _txt(388, 164, "NAME", 26).replace(f'fill="{INK}"',
                                                  f'fill="{ACCENT}"'))
    return svg(imp(130, 1.0) + divider + imp(370, 0.58) + named
               + '<path d="M40 280 L470 280" stroke-width="4"/>',
               w, 0.62, "14 89 483 221")


@doodle("chicken_licken",
        "One acorn, one bird certain the sky is falling, and the crowd already "
        "running.",
        ("figure", "scene", "failure", "signal"), ratio=0.487,
        figure="Chicken Licken")
def chicken_licken(w=440):
    """A misread signal, propagated at speed by people who did not check it.
    The acorn stays small and stays in frame — that is the joke."""
    # Everything used to float: all three birds' feet ended 13-14 units above
    # the ground line and the acorn hung 35 clear of it. The acorn now lies on
    # the floor and every bird stands on it.
    acorn = ('<ellipse cx="96" cy="273" rx="15" ry="19"/>'
             '<path d="M81 263 q15 -12 30 0" stroke-width="4"/>'
             '<path d="M96 251 L96 241" stroke-width="3"/>')
    def bird(x, y, s=1.0):
        # Paper knockout under the head, or head and body cross and close a
        # lens — the same accidental shape on all three.
        return (f'<ellipse cx="{x}" cy="{y}" rx="{int(30 * s)}" '
                f'ry="{int(24 * s)}"/>'
                f'<circle cx="{x + int(22 * s)}" cy="{y - int(22 * s)}" '
                f'r="{int(15 * s)}" fill="{PAPER}"/>'
                f'<path d="M{x + int(36 * s)} {y - int(24 * s)} '
                f'L{x + int(52 * s)} {y - int(20 * s)} '
                f'L{x + int(36 * s)} {y - int(16 * s)}" stroke-width="3"/>'
                f'<path d="M{x - int(8 * s)} {y + int(24 * s)} '
                f'L{x - int(8 * s)} {y + int(42 * s)} '
                f'M{x + int(10 * s)} {y + int(24 * s)} '
                f'L{x + int(10 * s)} {y + int(42 * s)}" stroke-width="3"/>')
    panic = "".join(f'<path d="M{x} 150 L{x - 6} 128 M{x + 14} 152 L{x + 20} 130" '
                    f'stroke-width="4"/>' for x in (206, 300, 384))
    return svg(acorn + bird(200, 250) + bird(296, 257, .85) + bird(382, 263, .7)
               + panic + '<path d="M40 292 L440 292" stroke-width="4"/>',
               w, 0.60, "21 108 439 214")


@doodle("sleeping_beauty_spindle",
        "Every spindle in the kingdom destroyed, and the one nobody found.",
        ("figure", "diagram", "failure"), ratio=0.526, accent=True,
        figure="Sleeping Beauty's spindle")
def sleeping_beauty_spindle(w=440):
    """Coverage that is complete except where it is not. The crossed ones are
    the work; the uncrossed one is the whole story."""
    def spindle(x, y, killed):
        s = (f'<path d="M{x} {y} L{x} {y + 54}" stroke-width="6"/>'
             f'<ellipse cx="{x}" cy="{y + 30}" rx="15" ry="9"/>')
        if killed:
            s += (f'<path d="M{x - 20} {y - 4} L{x + 20} {y + 58} '
                  f'M{x + 20} {y - 4} L{x - 20} {y + 58}" stroke-width="4"/>')
        return s
    grid = "".join(spindle(90 + c * 78, 150 + r * 86, not (r == 1 and c == 3))
                   for r in range(2) for c in range(4))
    ring = (f'<ellipse cx="324" cy="266" rx="40" ry="52" stroke="{ACCENT}" '
            f'stroke-width="6"/>')
    return svg(grid + ring, w, 0.60, "35 120 409 215")


# --- the wolf motif, post 9 ---------------------------------------------
#
# Post 9 runs the three pigs the whole way down the deck, so the wolf, the pig
# and the house are built once here and reused. The wolf is the LOAD — the
# actual buyer arriving — and the houses are the scoring methods, not the
# buyers. That mapping is the register's own reading of the figure: "straw is
# faster and gets you to the same shape; the difference only appears under
# load."

def _wolf_head(x: int, y: int, r: int = 30, face: int = 1,
               blowing: bool = False) -> str:
    """Humanoid wolf. Ears instead of the house three-hair tuft, which is what
    separates him from every other figure in the catalogue at feed size."""
    ears = (f'<path d="M{x - 20} {y - 22} L{x - 30} {y - 50} L{x - 4} {y - 30} Z" '
            f'fill="{PAPER}"/>'
            f'<path d="M{x + 20} {y - 22} L{x + 30} {y - 50} L{x + 4} {y - 30} Z" '
            f'fill="{PAPER}"/>')
    head = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}"/>'
    sx = x + face * (r - 6)
    snout = (f'<path d="M{sx} {y - 10} q{face * 40} -3 {face * 46} 13 '
             f'q{-face * 5} 13 {-face * 46} 6 Z" fill="{PAPER}"/>'
             f'<circle cx="{sx + face * 41}" cy="{y + 4}" r="4" fill="{INK}" '
             f'stroke="none"/>')
    eyes = (f'<circle cx="{x - 6 * face}" cy="{y - 10}" r="3.5" fill="{INK}" '
            f'stroke="none"/>'
            f'<circle cx="{x + 12 * face}" cy="{y - 12}" r="3.5" fill="{INK}" '
            f'stroke="none"/>')
    # No cheek curve when blowing: the first version drew an arc across the
    # jaw that read as a smile, which made him look delighted rather than
    # exerting. The gust lines carry the blowing on their own.
    return ears + head + snout + eyes


def _gust(x: int, y: int, face: int = 1, n: int = 4, length: int = 150,
          drop: int = 0) -> str:
    """The blow. Solid, not dashed — `_dash` already carries eight meanings in
    this catalogue and a ninth would make it carry none.

    `drop` exists because the wolf's snout sits at y≈250 and a house tops out
    near 338: without it the gust flies level, straight over the roof, and the
    drawing shows a wolf exhaling at the sky while a house falls down on its
    own. The lines have to arrive at the thing they knock over.
    """
    out = []
    for i in range(n):
        dy = (i - (n - 1) / 2) * 18
        out.append(f'<path d="M{x} {y + dy:.0f} q{face * length // 2} '
                   f'{dy * 0.3 + drop * 0.35:.0f} {face * length} '
                   f'{dy * 0.7 + drop:.0f}" '
                   f'stroke-width="{4 if i % 2 == 0 else 3}"/>')
    return "".join(out)


def _wolf(x: int, ground: int, face: int = 1, blowing: bool = False) -> str:
    """Head on a stick body, feet ON the ground line. Nine of seventeen fairy
    tale drawings floated above their own floor before the systemic pass; this
    one is built from the floor up so it cannot."""
    hip, neck = ground - 48, ground - 124
    arms = (f'M{x} {neck + 18} L{x - 34 * face} {neck + 48} '
            f'M{x} {neck + 16} L{x + 30 * face} {neck + 40}' if blowing else
            f'M{x} {neck + 18} L{x - 32} {neck + 50} '
            f'M{x} {neck + 18} L{x + 32} {neck + 50}')
    return (_wolf_head(x, neck - 30, 30, face, blowing)
            + f'<path d="M{x} {neck} L{x} {hip}"/>'
            + f'<path d="{arms}"/>'
            + f'<path d="M{x} {hip} L{x - 24} {ground} M{x} {hip} '
              f'L{x + 24} {ground}"/>')


def _pig(x: int, ground: int, scale: float = 1.0, mood: str = "calm") -> str:
    """Small, round, and unmistakably not the wolf: no ears above the skull
    line, a snout that reads as a disc rather than a cone.

    `mood` is "alarmed" or "calm", and it carries the outcome of the slide
    without a caption. The first version moved two eyebrows and nothing else,
    which is not an expression at feed size — the face has to change in three
    places at once (eyes, brows, mouth) before a reader registers it, which is
    how the Wimpy Kid faces work: one feature exaggerated past realism rather
    than four features nudged.
    """
    r = int(20 * scale)
    y = ground - int(62 * scale)
    # Ears sit OUT and slightly down, and are wider than they are tall. The
    # first version gave them the wolf's upright points and at feed size the
    # pig read as a smaller wolf, which inverts the scene.
    ears = (f'<path d="M{x - r + 3} {y - r + 9} q-14 -12 -17 2 q10 7 17 4 Z" '
            f'fill="{PAPER}"/>'
            f'<path d="M{x + r - 3} {y - r + 9} q14 -12 17 2 q-10 7 -17 4 Z" '
            f'fill="{PAPER}"/>')
    snout = (f'<ellipse cx="{x}" cy="{y + int(6 * scale)}" rx="{int(9 * scale)}" '
             f'ry="{int(7 * scale)}" fill="{PAPER}"/>'
             f'<circle cx="{x - int(3 * scale)}" cy="{y + int(6 * scale)}" '
             f'r="1.8" fill="{INK}" stroke="none"/>'
             f'<circle cx="{x + int(3 * scale)}" cy="{y + int(6 * scale)}" '
             f'r="1.8" fill="{INK}" stroke="none"/>')
    S = scale
    panic = mood == "alarmed"
    ey = y - int(7 * S)
    if panic:
        # X for eyes and an open mouth. Cartoon shorthand beats anatomy at feed
        # size: two crossed strokes read as "done for" at 20px, where a dot
        # plus a worried eyebrow reads as a dot.
        k = 5 * S
        eyes = "".join(
            f'<path d="M{ex - k:g} {ey - k:g} L{ex + k:g} {ey + k:g} '
            f'M{ex + k:g} {ey - k:g} L{ex - k:g} {ey + k:g}" stroke-width="3"/>'
            for ex in (x - int(9 * S), x + int(9 * S)))
        brow = ""
        mouth = (f'<ellipse cx="{x}" cy="{y + int(17 * S)}" rx="{int(6 * S)}" '
                 f'ry="{int(8 * S)}" fill="{INK}" stroke="none"/>')
        extra = (f'<path d="M{x - int(30 * S)} {y - int(24 * S)} l-7 -8 '
                 f'M{x + int(31 * S)} {y - int(12 * S)} l8 -4" stroke-width="3"/>')
    else:
        # Beaming: a smile plus rays. The rays start clear of the skull so they
        # read as radiance rather than more hair.
        eyes = "".join(f'<circle cx="{ex}" cy="{ey}" r="{2.6 * S:g}" '
                       f'fill="{INK}" stroke="none"/>'
                       for ex in (x - int(8 * S), x + int(8 * S)))
        brow = ""
        mouth = (f'<path d="M{x - int(10 * S)} {y + int(13 * S)} '
                 f'q{int(10 * S)} {int(12 * S)} {int(20 * S)} 0" stroke-width="3"/>')
        import math as _m
        rays = []
        for deg in (-150, -120, -90, -60, -30):
            a = _m.radians(deg)
            x1, y1 = x + _m.cos(a) * (r + 6), y + _m.sin(a) * (r + 6)
            x2, y2 = x + _m.cos(a) * (r + 16), y + _m.sin(a) * (r + 16)
            rays.append(f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" '
                        f'stroke-width="3"/>')
        extra = "".join(rays)
    legs = (f'<path d="M{x} {y + r} L{x} {ground - int(16 * scale)} '
            f'M{x} {ground - int(16 * scale)} L{x - int(13 * scale)} {ground} '
            f'M{x} {ground - int(16 * scale)} L{x + int(13 * scale)} {ground}" '
            f'stroke-width="4"/>')
    return (ears + f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}"/>'
            + snout + eyes + brow + mouth + extra + legs)


def _house(x: int, ground: int, material: str, w: int = 140,
           h: int = 118) -> str:
    """One shape, three fills. The shape is identical on purpose — that IS the
    figure, and the drawing stops arguing the moment the outlines differ."""
    apex = ground - h - 36
    shell = (f'<path d="M{x} {ground} L{x} {ground - h} L{x + w // 2} {apex} '
             f'L{x + w} {ground - h} L{x + w} {ground} Z" fill="{PAPER}"/>')
    if material == "plain":
        # No material at all. Used where the house is only standing in for
        # "the subject they are all talking about" — any hatch there would
        # claim a build method the slide is not making a claim about.
        return shell + (f'<path d="M{x + w // 2 - 20} {ground} '
                        f'L{x + w // 2 - 20} {ground - 46} q20 -18 40 0 '
                        f'L{x + w // 2 + 20} {ground} Z" stroke-width="4"/>')
    if material == "straw":
        vert = "".join(f'<path d="M{x + 12 + i * 13} {ground - 6} '
                       f'L{x + 20 + i * 13} {ground - h + 10}" stroke-width="2" '
                       f'opacity=".5"/>' for i in range(9))
        band = "".join(f'<path d="M{x + 7} {ground - 24 - j * 34} '
                       f'L{x + w - 7} {ground - 20 - j * 34}" stroke-width="2.5" '
                       f'opacity=".65"/>' for j in range(3))
        wisp = "".join(f'<path d="M{x + 16 + k * 24} {ground - 18 - (k % 3) * 30} '
                       f'l{13 - (k % 2) * 22} {-14 - (k % 2) * 5}" '
                       f'stroke-width="2" opacity=".55"/>' for k in range(5))
        fill = vert + band + wisp
    elif material == "sticks":
        fill = "".join(f'<path d="M{x + 14 + i * 16} {ground - 6} '
                       f'L{x + 14 + i * 16} {ground - h + 10}" stroke-width="3" '
                       f'opacity=".75"/>' for i in range(8))
    else:
        fill = ("".join(f'<path d="M{x + 8} {ground - 18 - r * 24} '
                        f'L{x + w - 8} {ground - 18 - r * 24}" stroke-width="3"/>'
                        for r in range(4))
                # Verticals run UP from their course, not down: running down
                # put the lowest row's perpends at ground+6, six units through
                # the floor the house is standing on.
                + "".join(f'<path d="M{x + 8 + c * 42 + (r % 2) * 21} '
                          f'{ground - 18 - r * 24} L{x + 8 + c * 42 + (r % 2) * 21} '
                          f'{ground - 42 - r * 24}" stroke-width="3"/>'
                          for r in range(4) for c in range(3)))
    return shell + fill


def _rubble(x: int, ground: int, w: int = 140, material: str = "straw") -> str:
    """What is left. The roof keeps its pitch on the floor so the thing that
    fell is identifiably the same house that stood on the slide before."""
    # A heap, not a tent. The first version drew seven short ticks under a
    # 34-unit roof and the whole thing read as a small pitched tent rather
    # than a house that had come down — too tidy, and far too small against a
    # 118-unit house on the slide before it.
    bits = "".join(
        f'<path d="M{x + 4 + i * 11} {ground} l{18 - (i % 4) * 7} '
        f'{-20 - (i % 5) * 11}" '
        f'stroke-width="{3 if material == "straw" else 4.5}" opacity=".85"/>'
        for i in range(13))
    # The roof LEANS. Drawn as a symmetric pitch standing on the floor it read
    # as a tent — a tidy triangle that looks pitched on purpose rather than
    # fallen. One slope steep, one shallow, the apex off-centre and tipped
    # downwind, so it reads as the same roof after it came off.
    roof = (f'<path d="M{x - 8} {ground} L{x + 30} {ground - 58} '
            f'L{x + w + 10} {ground - 20} L{x + w - 6} {ground} Z" '
            f'fill="{PAPER}" stroke-width="5"/>')
    return bits + roof


@doodle("wolf_sees_three_houses",
        "A wolf on the road looking at three houses of identical shape in "
        "straw, sticks and brick. He has not blown yet, and from where he "
        "stands there is nothing to choose between them.",
        ("figure", "scene", "failure"), ratio=0.320,
        figure="The three little pigs")
def wolf_sees_three_houses(w=760):
    """Post 9 cover. The whole post is in the fact that he cannot tell which
    is which from the road either — the test has not happened yet, so the
    straw one is still indistinguishable from the brick one."""
    G = 400
    houses = (_house(230, G, "straw") + _house(420, G, "sticks")
              + _house(610, G, "brick"))
    return svg(houses + _wolf(90, G, 1, False)
               + f'<path d="M30 {G} L770 {G}" stroke-width="4"/>',
               w, 0.320, "-16 163 845 270")


@doodle("wolf_blows_straw",
        "The wolf blowing, the straw house down to a pile with its roof flat "
        "on the ground, and the pig that was inside it out in the open.",
        ("figure", "scene", "failure"), ratio=0.493,
        figure="The three little pigs")
def wolf_blows_straw(w=560):
    """Keyword matching under real volume. The roof keeps its pitch on the
    floor so it is recognisably the same house that stood on the slide
    before — the delta is the house, and nothing else in the frame moves."""
    G = 400
    return svg(_rubble(320, G, 140, "straw") + _pig(505, G, 0.95, "alarmed")
               + _wolf(110, G, 1, True) + _gust(178, 244, 1, 4, 150, 74)
               + f'<path d="M60 {G} L580 {G}" stroke-width="4"/>',
               w, 0.476, "38 165 563 268")


@doodle("wolf_blows_sticks",
        "The same wolf, the same blow, and the stick house down in the same "
        "way. Heavier sticks on the floor, and the pig out in the open again.",
        ("figure", "scene", "failure"), ratio=0.493,
        figure="The three little pigs")
def wolf_blows_sticks(w=560):
    """The second-cheapest build. Drawn identically to the straw frame on
    purpose: a reader who sees the same picture twice concludes the material
    was never the thing that saved anybody, which is the argument."""
    G = 400
    return svg(_rubble(320, G, 140, "sticks") + _pig(505, G, 0.95, "alarmed")
               + _wolf(110, G, 1, True) + _gust(178, 244, 1, 4, 150, 74)
               + f'<path d="M60 {G} L580 {G}" stroke-width="4"/>',
               w, 0.476, "38 163 563 268")


@doodle("wolf_blows_brick",
        "The same wolf blowing just as hard at the brick house, which is "
        "still standing, with the pig inside it and not looking up.",
        ("figure", "scene", "signal"), ratio=0.493,
        figure="The three little pigs")
def wolf_blows_brick(w=560):
    """Third frame of a three-frame delta. The wolf and the gust are drawn
    from the same numbers as the two before, so the only thing that has
    changed across the three slides is the house — and the pig, who is the
    one mark that tells you the outcome without a caption."""
    G = 400
    # A doorway, knocked out of the brickwork in paper, so the pig stands in a
    # clear field. Drawn straight onto the courses he read as a sticker stuck
    # over the wall rather than somebody sheltering inside it.
    door = (f'<path d="M344 {G} L344 {G - 78} q46 -36 92 0 L436 {G} Z" '
            f'fill="{PAPER}" stroke-width="4"/>')
    return svg(_house(320, G, "brick") + door + _pig(390, G, 0.9, "calm")
               + _wolf(110, G, 1, True) + _gust(178, 244, 1, 4, 150, 74)
               + f'<path d="M60 {G} L580 {G}" stroke-width="4"/>',
               w, 0.476, "38 164 564 267")


@doodle("three_pigs_one_house",
        "Three pigs standing in front of one house, each with a different "
        "speech balloon. One subject between them, and not one of them is "
        "asking the same thing.",
        ("figure", "scene", "diagram"), ratio=0.395,
        figure="The three little pigs")
def three_pigs_one_house(w=560):
    """The three buyers. One house behind all three is the shared subject —
    the topic — and the balloons differ because the ask is what separates
    them. No words in the balloons: the rules are different lengths and
    different counts, which carries "not the same question" at feed size
    where three lines of text would not survive."""
    G = 400
    # Tall enough that the apex clears the middle balloon. At h=112 the peak
    # sat at y=252, under a balloon whose top is 228, so the one mark that
    # says "house" was occluded and it read as a plain box.
    house = _house(210, G, "plain", 220, 150)
    def say(x, n, top):
        rules = "".join(f'<path d="M{x - 30} {top + 20 + i * 17} '
                        f'L{x + 30 - i * 13} {top + 20 + i * 17}" '
                        f'stroke-width="3.5"/>' for i in range(n))
        return (f'<rect x="{x - 42}" y="{top}" width="84" height="{26 + n * 17}" '
                f'rx="10" fill="{PAPER}" stroke-width="4"/>'
                + rules
                + f'<path d="M{x - 10} {top + 26 + n * 17} L{x - 2} '
                  f'{top + 44 + n * 17} L{x + 14} {top + 26 + n * 17}" '
                  f'fill="{PAPER}" stroke-width="4"/>')
    # Balloon tops solved backwards from the tail tip: a pig's skull crown is
    # at G-82, so each tail has to land near 306 or the balloon reads as
    # weather. top = 262 - n*17 puts every tail in the same place however many
    # rules the balloon carries.
    pigs = "".join(say(x, n, 262 - n * 17) + _pig(x, G, 1.0, "calm")
                   for x, n in ((108, 1), (326, 2), (512, 3)))
    return svg(house + pigs
               + f'<path d="M30 {G} L570 {G}" stroke-width="4"/>',
               w, 0.395, "-2 186 605 239")


# --- small marks for the quiet slides of post 9 -------------------------
#
# These are marginal, not scenes: one object each, no argument of their own.
# They exist because a slide carrying a single sentence and nothing else reads
# as unfinished next to ten slides that carry a drawing — but forcing a full
# scene onto a one-line slide is how `price_tag` ended up on a slide about
# what lead-gen copy assumes.

@doodle("pipeline_equals_wolf",
        "The word PIPELINE, an equals sign, and the wolf's head. The thing "
        "that tests your scoring, named.",
        ("object", "marginalia", "signal"), ratio=0.231)
def pipeline_equals_wolf(w=440):
    """An equation, because the slide's whole job is to say the wolf was never
    a metaphor for a benchmark — he is the buyers, arriving."""
    return svg(_txt(130, 96, "PIPELINE", 46) + _txt(286, 96, "=", 46)
               + _wolf_head(374, 70, 34, 1, False),
               w, 0.231, "-41 -3 552 128")


@doodle("straw_bundle",
        "A bundle of straw lying on its side, tied once at the waist, fanning "
        "out to points at both ends.",
        ("object", "marginalia"), ratio=0.56,
        ref="searched 'straw bundle sheaf doodle line drawing' plus Vatsal's "
            "reference photo, 2026-10-06. The form is a HORIZONTAL double fan "
            "tied at the waist with a wrapped cord, tips pointed, no grain "
            "heads. Two earlier attempts invented a vertical hourglass with "
            "wheat ears, which is a different object.")
def straw_bundle(w=300):
    """Third attempt, and the first one drawn from the thing rather than from
    an idea of the thing.

    What the reference actually shows, and both earlier versions missed: it
    lies DOWN, the fan is wide and spiky rather than a gathered column, the tie
    is a cord wrapped several times rather than a box, and there are no grain
    heads on it at all — grain heads make it wheat, and wheat is a crop while
    straw is what is left after the crop. The slide is about the cheap material,
    so the cheap material is what has to be on the page.
    """
    # Each straw is ONE path from tip to tip, near-parallel through the tie
    # and splayed at both ends. Drawn as two separate fans meeting at the waist
    # it read as a bowtie clamped in the middle — the continuity is what makes
    # it one bundle rather than two brushes held together.
    straws = []
    for i in range(9):
        d = i - 4
        wy = 80 + d * 2.5                     # waist: nearly parallel
        ty = 80 + d * 16                      # tips: fanned
        ex = abs(d) * 8
        straws.append(f'<path d="M{34 + ex} {ty} L138 {wy:.0f} L162 {wy:.0f} '
                      f'L{266 - ex} {ty}" stroke-width="{3.5 if abs(d) < 2 else 2.5}"/>')
    strays = ('<path d="M150 62 L104 36 M152 98 L108 122" stroke-width="2.5" '
              'opacity=".75"/>')
    # The cord sits on a knocked-out band. Drawn straight onto the straws,
    # four overlapping wraps fused with the ink under them into one dark
    # rectangle and the binding read as a clamp.
    tie = (f'<path d="M133 55 L169 55 L169 105 L133 105 Z" fill="{PAPER}" '
           f'stroke="none"/>'
           + "".join(f'<path d="M{139 + k * 11} 57 q5 23 0 46" '
                     f'stroke-width="4"/>' for k in range(3)))
    return svg(f'<g transform="rotate(-9 150 80)">'
               + "".join(straws) + strays + tie + '</g>',
               w, 0.56, "-7 -10 317 178")


@doodle("hammer_screwdriver_cross",
        "A hammer and a screwdriver crossed, the way a crest crosses two "
        "swords. The tools swapped one for the other.",
        ("object", "marginalia", "signal"), ratio=0.92)
def hammer_screwdriver_cross(w=200):
    """The swap drawn as a crest: two tools that do different jobs, presented
    as if they were interchangeable, which is the slide's whole complaint."""
    hammer = ('<g transform="rotate(-34 110 110)">'
              '<path d="M104 56 L116 56 L116 180 L104 180 Z" stroke-width="4"/>'
              '<path d="M78 34 L142 34 L142 58 L126 58 L120 48 L100 48 '
              'L94 58 L78 58 Z" stroke-width="4"/></g>')
    driver = ('<g transform="rotate(36 110 110)">'
              '<path d="M100 44 L120 44 L120 104 L100 104 Z" stroke-width="4"/>'
              '<path d="M106 104 L114 104 L114 166 L106 166 Z" stroke-width="4"/>'
              '<path d="M104 166 L116 166 L116 182 L104 182 Z" stroke-width="4"/>'
              '</g>')
    return svg(hammer + driver, w, 0.92, "6 6 208 192")


@doodle("brick_beaming",
        "One brick, with rays coming off it. The slowest thing to lay and the "
        "only one still standing.",
        ("object", "marginalia", "signal"), ratio=0.74)
def brick_beaming(w=210):
    """Beaming, by the catalogue's own convention — the same rays a happy face
    gets. The brick is the thing that survived the wolf, so it is allowed to
    look pleased with itself."""
    import math as _m
    brick = ('<path d="M46 86 L164 86 L164 134 L46 134 Z" stroke-width="5"/>'
             '<path d="M46 110 L164 110" stroke-width="3"/>'
             '<path d="M86 86 L86 110 M124 110 L124 134" stroke-width="3"/>')
    rays = "".join(
        f'<path d="M{105 + _m.cos(_m.radians(d)) * 76:.0f} '
        f'{110 + _m.sin(_m.radians(d)) * 46:.0f} '
        f'L{105 + _m.cos(_m.radians(d)) * 96:.0f} '
        f'{110 + _m.sin(_m.radians(d)) * 62:.0f}" stroke-width="3.5"/>'
        for d in (-150, -115, -65, -30, 30, 65, 115, 150))
    return svg(brick + rays, w, 0.74, "3 24 208 151")
