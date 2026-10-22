"""Drawings for the figures in `kb/10-figurative-register.md`.

The register holds 156 figures and the byline skill says to reach for one before
writing a sentence. Until this file existed the catalogue could draw almost none
of them, so a post that picked *cargo cult* or *belling the cat* got a generic
box and an arrow. Every doodle here carries `figure=` naming its register entry,
so the path runs:

    proposition -> kb/10 figure -> doodles.for_figure("cargo cult") -> drawing

    python -c "import doodles; print(doodles.figures())"

Same drawing rules as `catalogue.py`: black line, deliberately a little wrong,
draw the joke and not the object. A figure drawn as its literal noun is the
failure mode here — an elephant is an animal, an elephant with three hands on
three different parts of it is the argument.
"""
from __future__ import annotations

import math

from . import ACCENT, INK, PAPER, doodle, svg
from .catalogue import _body, _head


def _dash(d: str, sw: int = 4) -> str:
    return f'<path d="{d}" stroke-width="{sw}" stroke-dasharray="11 9"/>'


def _label(x: int, y: int, s: str, size: int = 20) -> str:
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{INK}" '
            f'stroke="none" font-family="inherit" text-anchor="middle">{s}</text>')


# --- it worked, but by accident -------------------------------------------

@doodle("broken_clock", "A stopped clock. Right twice a day, wrong the rest.",
        ("figure", "object", "failure"), ratio=1.0,
        figure="A broken clock is right twice a day")
def broken_clock(w=240):
    # First pass drew a tidy clock with a nick on the rim: it read as a clock,
    # not as a STOPPED clock, which is the entire figure. The crack now crosses
    # the whole face and the second hand lies in the well where it fell.
    ticks = "".join(
        f'<path d="M{150 + 96 * math.cos(a)} {150 + 96 * math.sin(a)} '
        f'L{150 + 110 * math.cos(a)} {150 + 110 * math.sin(a)}" stroke-width="4"/>'
        for a in [i * math.pi / 6 for i in range(12)])
    crack = ('<path d="M196 42 L178 96 L214 118 L186 176 L224 206 L198 258" '
             'stroke-width="4"/>')
    # The hour hand used to run to (204,184) and crossed the crack at 28% of
    # its own length, then ran alongside it: at 900px the two fused into one
    # zigzag and the hand stopped reading as a hand. The crack lives entirely
    # at x>=178, so the hand now points left, where there is nothing to merge
    # with. (The audit's (196,196) is 22 from the crack's VERTEX but only 9.5
    # from the segment through it, which stroke 7 + stroke 4 + WOBBLE closes.)
    return svg(
        f'<circle cx="150" cy="150" r="118"/>{ticks}'
        f'<path d="M150 150 L150 76 M150 150 L95 182" stroke-width="7"/>'
        f'<circle cx="150" cy="150" r="8" fill="{INK}" stroke="none"/>'
        f'{crack}'
        f'<path d="M104 236 L184 244" stroke-width="4"/>',
        w, 1.0, "19 19 262 262")


# --- we copied the shape, not the mechanism -------------------------------

@doodle("cargo_cult",
        "A control tower of sticks and headphones of coconut. No plane comes.",
        ("figure", "scene", "failure"), ratio=0.86, figure="Cargo cult")
def cargo_cult(w=360):
    # Floor pass. The legs stopped at y=300 over a ground line at 340 — 40
    # units of air, while the figure's feet landed at 336 and touched. They are
    # extended ALONG their own lines rather than re-aimed at (120,340), which
    # keeps both rungs flush with the legs instead of leaving 5-unit nubs.
    tower = ('<path d="M113 340 L146 150 M213 340 L180 150 '
             'M132 230 L194 230 M126 262 L200 262"/>'
             '<path d="M140 150 L186 150 L186 116 L140 116 Z"/>')
    aerial = '<path d="M163 116 L163 78 M146 88 L180 88" stroke-width="4"/>'
    # The ear cups were r=14 at 28 from a r=26 head, so each one cut a 12-unit
    # lens out of the face with an eye sitting inside it and the whole thing
    # read as spectacles; the band then ran across the forehead, closing two
    # more. r=12 at 38 is exactly tangent, so the cup sits AGAINST the head and
    # crosses nothing, and the band goes over the crown clear of the skull.
    # (The audit's (266,214)/(334,214) at r=12 is 34 apart against 26+12=38 —
    # still intersecting, so it would have kept the lens it was removing.)
    figure = (_head(300, 214, 26, "ok")
              + '<path d="M300 240 L300 296 M300 254 L272 280 M300 254 L328 280 '
                'M300 296 L284 336 M300 296 L316 336"/>'
              # coconut halves over the ears, wired to nothing
              + '<circle cx="262" cy="214" r="12"/><circle cx="338" cy="214" r="12"/>'
              + '<path d="M262 202 q38 -36 76 0" stroke-width="4"/>')
    sky = _dash("M60 66 q90 -26 180 0", 4)
    return svg(tower + aerial + figure + sky
               + f'<path d="M60 340 L380 340" stroke-width="4"/>',
               w, 0.86, "32 37 375 323")


@doodle("potemkin_village",
        "A row of housefronts with nothing behind them, held up by props.",
        ("figure", "scene", "failure"), ratio=0.527, figure="A Potemkin village")
def potemkin_village(w=440):
    fronts = "".join(
        f'<path d="M{x} 210 L{x} 96 L{x + 46} 62 L{x + 92} 96 L{x + 92} 210"/>'
        f'<rect x="{x + 32}" y="140" width="30" height="70"/>'
        for x in (60, 172, 284))
    # Each prop used to cross its own door's right edge, closing a triangle
    # between prop, doorframe and ground. Shifted right by 22 it starts clear
    # of the door and its top lands ON the facade's right-hand vertical.
    # (The audit says all three "end mid-air at y=150, touching nothing": they
    # ended at x+90 against a wall at x+92, i.e. inside the stroke. Measured
    # wrong — the crossing at the door is the defect that is actually there.)
    props = "".join(f'<path d="M{x} 210 L{x + 20} 150" stroke-width="4"/>'
                    for x in (132, 244, 356))
    return svg(fronts + props + '<path d="M40 210 L420 210"/>',
               w, 0.62, "21 37 416 218")


# --- the measure ate the thing it measured --------------------------------

@doodle("goodhart_gauge",
        "The dial pinned at maximum, and the thing it was measuring on the floor.",
        ("figure", "diagram", "data", "failure"), ratio=0.5,
        figure="Goodhart's law", accent=True)
def goodhart_gauge(w=380):
    # Three construction passes.
    #   RED. The needle was the accent, so the red WAS the reading — the whole
    #   substance of the left half — and the black arc, pivot and ticks were
    #   furniture around it. The needle is ink now and the one red mark is a
    #   ring on its tip, which is the black mark the drawing is judging and
    #   which the ring lands on (the tip sits at r=101 on a r=100 rim, so the
    #   ring crosses needle and rim both).
    #   FLOORS. The dial's baseline was y=200 and the chart's x-axis y=250:
    #   two halves of one drawing standing 50 apart. The dial drops 50 and the
    #   two now share y=250.
    #   ENDS. The ticks stopped at r=96 against a r=100 rim and read detached;
    #   the sagging curve stopped at (420,238), short of its own axis in both
    #   x and y. Both now reach.
    dial = ('<path d="M70 250 a100 100 0 0 1 200 0" />'
            '<path d="M70 250 L270 250" stroke-width="4"/>'
            '<path d="M170 250 L262 208" stroke-width="6"/>'
            f'<circle cx="170" cy="250" r="8" fill="{INK}" stroke="none"/>'
            f'<circle cx="262" cy="208" r="16" stroke="{ACCENT}" '
            f'stroke-width="5"/>')
    ticks = "".join(f'<path d="M{170 + 86 * math.cos(a)} '
                    f'{250 - 86 * math.sin(a)} '
                    f'L{170 + 100 * math.cos(a)} '
                    f'{250 - 100 * math.sin(a)}" stroke-width="3"/>'
                    for a in [0.3, 0.9, 1.57, 2.25, 2.85])
    # The real thing, sagging, while the gauge reads full
    real = ('<path d="M300 130 L300 250 M300 250 L430 250" stroke-width="4"/>'
            '<path d="M300 160 q46 90 130 90"/>')
    return svg(dial + ticks + real, w, 0.78, "43 83 414 207")


@doodle("texas_sharpshooter",
        "Holes in the barn first, the target painted round them afterwards.",
        ("figure", "diagram", "data", "failure"), ratio=0.74,
        figure="Texas sharpshooter fallacy", accent=True)
def texas_sharpshooter(w=380):
    # Boundary pass, and the audit's one coordinate was two errors.
    # Measured properly — a r=8 dot at distance d spans [d-8, d+8]; the r=28
    # ring's band spans [25.5, 30.5] — THREE of the four hits straddled it,
    # not one: (262,172) at d=26.0, (268,210) at 21.3 and (240,214) at 21.6
    # all put ink across 25.5. And the suggested move of (262,172) to
    # (256,182) lands 7.2 from (250,186), which fuses two r=8 dots into the
    # peanut already visible at 900px.
    # Four dots cannot be both inside r=28 and apart: the best four points can
    # do inside a disc of radius 15 is 21.2 between neighbours, and 18.4 is
    # already fusing here. So the target grows instead — same 24-unit gap
    # between the rings, every hit now clears the inner band by 3.5 or more,
    # and the nearest outlier still clears the outer band by 9. The one dot
    # that moves is (250,186), which was the other half of the peanut.
    holes = [(130, 120), (300, 96), (188, 250), (228, 186), (268, 210),
             (240, 214), (262, 172), (96, 226), (330, 260)]
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}" '
                   f'stroke="none"/>' for x, y in holes)
    rings = "".join(f'<circle cx="252" cy="196" r="{r}" stroke="{ACCENT}" '
                    f'stroke-width="5"/>' for r in (40, 64))
    wall = ('<path d="M60 70 L370 70 L370 290 L60 290 Z" stroke-width="4"/>'
            '<path d="M60 130 L370 130 M60 190 L370 190 M60 250 L370 250" '
            'stroke-width="2" opacity=".35"/>')
    return svg(wall + dots + rings, w, 0.74, "40 50 350 260")


# --- everyone sees one part ------------------------------------------------

def _blind_man(x: int, ground: int, face: int, hand: tuple[int, int]) -> str:
    """A person with dark glasses and a white cane, one hand out on the animal.

    Searched "blind person doodle dark glasses white cane" 2026-10-09: every
    reference builds it from exactly those two props, and they are the only
    two marks that say "blind" without a caption. The earlier version of this
    drawing used three disembodied circles for hands, which read as balloons
    stuck to an elephant.

    The cane always runs DOWN AND FORWARD to the floor. A cane drawn held
    upright is a stick; it is the contact with the ground that makes it a cane.
    """
    hy = ground - 132
    head = f'<circle cx="{x}" cy="{hy}" r="23" fill="{PAPER}"/>'
    glasses = (f'<circle cx="{x - 9}" cy="{hy - 3}" r="7.5" fill="{INK}" '
               f'stroke="none"/>'
               f'<circle cx="{x + 9}" cy="{hy - 3}" r="7.5" fill="{INK}" '
               f'stroke="none"/>'
               f'<path d="M{x - 2} {hy - 3} L{x + 2} {hy - 3}" '
               f'stroke-width="3"/>')
    torso = f'<path d="M{x} {ground - 109} L{x} {ground - 56}"/>'
    reach = f'<path d="M{x} {ground - 99} L{hand[0]} {hand[1]}"/>'
    grip = (x - face * 24, ground - 86)
    cane = (f'<path d="M{x} {ground - 99} L{grip[0]} {grip[1]}"/>'
            f'<path d="M{grip[0]} {grip[1]} L{grip[0] - face * 16} {ground}" '
            f'stroke-width="4"/>')
    legs = (f'<path d="M{x} {ground - 56} L{x - 19} {ground} '
            f'M{x} {ground - 56} L{x + 19} {ground}"/>')
    return head + glasses + torso + reach + cane + legs


@doodle("blind_elephant",
        "Three hands on three parts of the same animal, describing three animals.",
        ("figure", "scene"), ratio=0.418, figure="The blind men and the elephant")
def blind_elephant(w=620):
    """Redrawn 2026-10-09 to Vatsal's reference silhouette, then again to put
    actual people in it.

    The elephant is one rounded dome with an oversized ear, a thick curved
    trunk and two stub legs, which is how every doodle reference builds it and
    is what makes the animal nameable in one beat. The three men are drawn
    after it with paper-filled heads, so the one in front occludes the body and
    the scene reads as depth rather than as stickers.
    """
    # The animal is drawn BIG against the men on purpose. At the first size a
    # standing man's head landed at the elephant's mid-body, right inside the
    # ear, and he read as trapped in a bubble rather than standing in front of
    # a leg. Scaled up, every head sits in the lower third of the body, which
    # is where a person standing beside an elephant actually comes to.
    body = ('<path d="M150 300 q-16 -198 132 -236 q132 -34 202 42 '
            f'q50 54 50 140 q0 34 -6 54 L150 300 Z" fill="{PAPER}"/>')
    trunk = ('<path d="M528 180 q58 -56 96 -12 q34 38 -8 84 q-24 26 -34 52" '
             f'stroke-width="18" fill="none" stroke-linecap="round"/>')
    ear = ('<path d="M248 108 q112 -16 114 60 q2 74 -42 102 q-72 16 -90 -42 '
           f'q-14 -68 18 -120 Z" fill="{PAPER}"/>')
    eye = '<circle cx="452" cy="168" r="6" fill="#111111" stroke="none"/>'
    legs = "".join(f'<path d="M{x} 300 L{x} 330 L{x + 52} 330 L{x + 52} 300" '
                   f'stroke-width="5" fill="none"/>' for x in (190, 392))
    men = (_blind_man(74, 330, 1, (150, 258))        # the flank
           + _blind_man(300, 330, -1, (392, 314))    # a front leg
           + _blind_man(672, 330, -1, (604, 262)))   # the trunk
    return svg(body + ear + eye + trunk + legs + men
               + '<path d="M24 330 L740 330" stroke-width="4"/>',
               w, 0.418, "-25 23 809 338")


# --- good idea, nobody can execute it --------------------------------------

@doodle("belling_the_cat",
        "Everyone agrees the bell is the answer. Nobody is walking over there.",
        ("figure", "scene", "failure"), ratio=0.60, figure="Belling the cat")
def belling_the_cat(w=460):
    # Floor pass: there was no ground line at all and the two parties sat at
    # different baselines (mouse 286, cat 274). One floor at y=290, and the cat
    # dropped 16 onto it. The bell's stem used to stop dead in the sky; it ends
    # in a suspension ring, so the object closes instead of fraying.
    cat = ('<path d="M290 266 q0 -58 56 -58 q56 0 56 58 q0 24 -18 24 L308 290 '
           'q-18 0 -18 -24 Z"/>'
           '<path d="M300 216 L292 184 L322 204 M392 216 L400 184 L370 204"/>'
           '<circle cx="326" cy="244" r="4" fill="#111111" stroke="none"/>'
           '<circle cx="366" cy="244" r="4" fill="#111111" stroke="none"/>'
           '<path d="M402 284 q40 4 36 -34" stroke-width="4"/>')
    bell = ('<path d="M196 150 q0 -30 24 -30 q24 0 24 30 l6 18 L190 168 Z"/>'
            '<circle cx="220" cy="110" r="10"/>'
            '<circle cx="220" cy="176" r="6"/>')
    # The head circle used to sit ON the body's upper-right arc, so the two
    # outlines crossed and closed a lens that read as one blob with an eye in
    # it. Paper knockout, and bigger, so it reads as a head over a body.
    mice = "".join(f'<path d="M{x} 290 q-16 0 -16 -14 q0 -16 20 -16 q20 0 20 16 '
                   f'q0 14 -16 14 Z"/>'
                   f'<circle cx="{x + 18}" cy="258" r="10" fill="{PAPER}"/>'
                   for x in (70, 128))
    return svg(cat + bell + mice + _dash("M156 250 L282 250")
               + '<path d="M50 290 L430 290" stroke-width="4"/>',
               w, 0.60, "29 82 436 262")


# --- we kept going because we'd already paid ------------------------------

@doodle("sunk_cost",
        "Still digging, with the ladder right there.",
        ("figure", "scene", "failure"), ratio=0.619)
def sunk_cost(w=340):
    hole = ('<path d="M40 130 L110 130 q10 0 10 24 L120 300 L250 300 L250 154 '
            'q0 -24 12 -24 L340 130" stroke-width="5"/>')
    person = (_head(168, 208, 22, "flat")
              + '<path d="M168 230 L168 274 M168 240 L202 258 M168 240 L142 262"/>')
    spade = ('<path d="M204 258 L238 286" stroke-width="4"/>'
             '<path d="M232 280 L252 296 L242 306 L222 290 Z"/>')
    ladder = ('<path d="M286 300 L306 140 M316 300 L336 140" stroke-width="4"/>'
              + "".join(f'<path d="M{296 - i * 2.4} {282 - i * 34} '
                        f'L{326 - i * 2.4} {282 - i * 34}" stroke-width="3"/>'
                        for i in range(5)))
    return svg(hole + person + spade + ladder, w, 0.80, "19 110 341 211")


# --- the fix created the problem -------------------------------------------

@doodle("cobra_effect",
        "A bounty on cobras, and a shed out back where they are now bred.",
        ("figure", "scene", "failure"), ratio=0.70, figure="The cobra effect",
        accent=True)
def cobra_effect(w=400):
    # RED pass. The accent used to draw the notice's two text lines at stroke
    # 5 — the poster's own content, substance and not comment, and the only
    # red in the catalogue measured 14px from the nearest black mark. The
    # lines are ink now and the single red mark is the causal arrow, which
    # annotates (it says this produced that), carries the judgement, and lands
    # its tip ON the basket the snakes come out of.
    poster = ('<path d="M60 70 L200 70 L200 190 L60 190 Z"/>'
              '<path d="M78 104 L182 104 M78 130 L182 130" stroke-width="5"/>'
              '<path d="M78 158 L150 158" stroke-width="4"/>'
              # ...and the notice stood on nothing, 110 above the ground line
              '<path d="M130 190 L130 300" stroke-width="5"/>')
    basket = ('<path d="M250 270 q0 -46 56 -46 q56 0 56 46 L346 300 L266 300 Z"/>'
              '<path d="M250 268 L362 268" stroke-width="4"/>')

    # Both snakes used to curl the same way from bases 32 apart, so the second
    # one's stem ran into the first one's hook around (313,170) with no
    # over-under and the two closed a shape. Moving them apart cannot work —
    # the bases have to stay near the dome's apex to sit on it, and the hooks
    # reach 55 — and gordian_knot's paper knockout, tried first, cut the hook
    # off its own head because the two run near-PARALLEL at the crossing
    # rather than across it. Mirroring one makes them diverge from the base
    # up: at y=170 they are 54 apart and they never meet.
    def snake(x: int, flip: int = 1) -> str:
        d = (f"M{x} 224 q{-4 * flip} -40 {14 * flip} -54 "
             f"q{20 * flip} -16 {34 * flip} 4 q{10 * flip} 14 {-4 * flip} 24")
        return (f'<path d="{d}" stroke-width="5"/>'
                f'<circle cx="{x + 46 * flip}" cy="196" r="4" fill="{INK}" '
                f'stroke="none"/>')

    arrow = (f'<path d="M208 132 q42 52 58 102" stroke="{ACCENT}" '
             f'stroke-width="5"/>'
             f'<path d="M269 216 L266 234 L253 221" stroke="{ACCENT}" '
             f'stroke-width="5"/>')
    return svg(poster + arrow + snake(290, -1) + snake(316) + basket
               + '<path d="M40 300 L380 300" stroke-width="4"/>',
               w, 0.70, "22 50 380 267")


# --- suppressing it spread it ----------------------------------------------

@doodle("streisand_effect",
        "One thing covered up, and everyone now looking at exactly that thing.",
        ("figure", "scene", "failure"), ratio=0.72, figure="Streisand effect",
        accent=True)
def streisand_effect(w=400):
    # Floor pass, and the worst float in the set: the house's base was y=260
    # against a ground line at 300, so 40 units of clear air sat under it and
    # the ground line did no work at all. Walls and door both reach 300 now.
    house = ('<path d="M150 300 L150 160 L220 112 L290 160 L290 300 Z"/>'
             '<rect x="200" y="246" width="40" height="54"/>')
    # The bar overhung the walls (x 150..290) by 14 each side plus an 11-unit
    # cap, so it read as a stripe passing behind rather than a bar laid on
    # this house. At 158..282 the round caps land on 147..293 — the wall
    # strokes exactly, nothing beyond them.
    bar = f'<path d="M158 170 L282 170" stroke="{ACCENT}" stroke-width="22"/>'
    eyes = "".join(f'<path d="M{x - 24} {y} q24 -20 48 0 q-24 20 -48 0"/>'
                   f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}" stroke="none"/>'
                   for x, y in ((70, 96), (370, 96), (62, 226), (378, 222),
                                (218, 62)))
    return svg(house + bar + eyes + '<path d="M60 300 L380 300" stroke-width="4"/>',
               w, 0.72, "19 32 400 289")


# --- we killed the source to get the output --------------------------------

@doodle("golden_goose",
        "One egg a day was not a fast enough roadmap.",
        ("figure", "scene", "failure"), ratio=0.569,
        figure="The goose and the golden eggs")
def golden_goose(w=380):
    # The axe read as a flag on a pole, and the egg was hidden behind the bird.
    # Wedge head on a short haft, and the egg out front where it is the point.
    # Floor pass. The neck used to START at (216,188), 19 units inside the body
    # outline, leaving a stray tick in the middle of the bird; it now begins on
    # the outline at (236,180). The head was an open hook whose throat just
    # stopped in mid-air — it closes back onto the outline at (248,201), so the
    # neck has two sides. Legs and axe both hovered above the ground line at
    # y=314; both now reach it.
    goose = ('<path d="M150 266 q-36 -6 -36 -48 q0 -54 68 -54 q68 0 68 54 '
             'q0 42 -36 48 Z"/>'
             '<path d="M236 180 q0 -46 26 -64 q32 -4 32 28 q0 24 -24 26 '
             'q-12 22 -22 31"/>'
             '<circle cx="278" cy="128" r="4" fill="#111111" stroke="none"/>'
             '<path d="M292 142 L318 148 L292 158" stroke-width="4"/>'
             '<path d="M150 266 L148 314 M194 268 L192 314" stroke-width="4"/>')
    egg = '<ellipse cx="88" cy="284" rx="24" ry="30"/>'
    # A wedge on top of a vertical pole reads as a flag. An axe reads as an axe
    # when the haft is angled and the bit hangs off the SIDE of it with a
    # curved cutting edge.
    axe = ('<path d="M330 314 L398 164" stroke-width="8"/>'
           '<path d="M392 178 q44 -26 58 6 q-22 36 -62 30 q10 -18 4 -36 Z" '
           'stroke-width="6"/>')
    return svg(goose + egg + axe + '<path d="M50 314 L430 314" stroke-width="4"/>',
               w, 0.70, "32 88 437 248")


# --- we counted it too early -----------------------------------------------

@doodle("counting_chickens",
        "Six on the tally, one actually hatched.",
        ("figure", "data", "failure"), ratio=0.56,
        accent=True)
def counting_chickens(w=420):
    eggs = "".join(f'<ellipse cx="{x}" cy="232" rx="26" ry="33"/>'
                   for x in (78, 142, 206, 270, 334))
    tally = (f'<path d="M78 96 L78 146 M104 96 L104 146 M130 96 L130 146 '
             f'M156 96 L156 146 M182 96 L182 146" stroke-width="5"/>'
             f'<path d="M68 142 L192 100" stroke="{ACCENT}" stroke-width="5"/>'
             f'<path d="M212 96 L212 146" stroke-width="5"/>')
    chick = ('<circle cx="398" cy="222" r="24"/>'
             '<circle cx="392" cy="216" r="4" fill="#111111" stroke="none"/>'
             '<path d="M420 224 L440 230 L420 236" stroke-width="4"/>'
             '<path d="M380 250 q18 22 38 0" stroke-width="4"/>'
             '<path d="M372 262 q26 14 52 0" stroke-width="3"/>')
    return svg(tally + eggs + chick, w, 0.56, "33 68 427 238")


# --- we argued about the easy part -----------------------------------------

@doodle("bikeshed",
        "Two minutes on the reactor, ninety on the colour of the bike shed.",
        ("figure", "scene", "failure"), ratio=0.60, figure="Bikeshedding")
def bikeshed(w=460):
    # Floor pass. The dome's base sat at y=250 against a ground line at 270, so
    # it hung 20 units in the air while the shed beside it stood flush on the
    # same line. The whole reactor drops 20 and the two share one floor.
    reactor = ('<path d="M70 270 q0 -54 46 -54 q46 0 46 54 Z"/>'
               '<path d="M70 270 L162 270" stroke-width="4"/>'
               '<path d="M116 216 L116 194" stroke-width="3"/>')
    shed = ('<path d="M240 270 L240 160 L336 108 L432 160 L432 270 Z"/>'
            '<rect x="300" y="200" width="70" height="70"/>'
            '<path d="M240 160 L432 160" stroke-width="4"/>')
    chatter = "".join(
        f'<path d="M{x} {y} q-26 0 -26 -20 q0 -20 30 -20 q30 0 30 20 '
        f'q0 20 -26 20 l-12 14 Z" stroke-width="4"/>'
        for x, y in ((266, 84), (350, 62), (424, 88)))
    return svg(reactor + shed + chatter
               + '<path d="M50 270 L448 270" stroke-width="4"/>',
               w, 0.60, "12 2 482 290")


# --- destroyed by the thing we built ---------------------------------------

@doodle("icarus", "The wings worked. That was the problem.",
        ("figure", "scene", "failure"), ratio=1.069, figure="Icarus")
def icarus(w=320):
    sun = ('<circle cx="236" cy="80" r="40"/>'
           + "".join(f'<path d="M{236 + 52 * math.cos(a)} '
                     f'{80 + 52 * math.sin(a)} '
                     f'L{236 + 70 * math.cos(a)} '
                     f'{80 + 70 * math.sin(a)}" stroke-width="4"/>'
                     for a in [i * 3.14159 / 4 for i in range(8)]))
    figure = (_head(140, 214, 20, "sad")
              + '<path d="M140 234 L140 280 M140 280 L122 322 M140 280 L160 322"/>')
    wings = ('<path d="M140 244 q-56 -34 -78 -6 q34 18 62 22"/>'
             '<path d="M140 244 q56 -34 78 -6 q-34 18 -62 22"/>')
    feathers = "".join(f'<path d="M{x} {y} q10 12 -4 22" stroke-width="3"/>'
                       for x, y in ((186, 290), (212, 254), (96, 300)))
    return svg(sun + wings + figure + feathers, w, 0.92, "24 -5 332 355")


# --- absurdly complex for a simple job -------------------------------------

@doodle("rube_goldberg",
        "Nine stages of machinery to do the thing a person could have done.",
        ("figure", "diagram", "failure"), ratio=0.58,
        figure="A Rube Goldberg machine")
def rube_goldberg(w=480):
    # The ramp used to stop at (190,160) and a dashed stub then ran back LEFT
    # and down to the lever, which drew a hook at the ramp's foot. It now ends
    # on the lever's own left end, so the ball rolls off onto it.
    ramp = '<path d="M50 96 L180 176" stroke-width="5"/>'
    ball = '<circle cx="64" cy="82" r="16"/>'
    lever = ('<path d="M180 176 L280 176" stroke-width="5"/>'
             '<path d="M230 176 L230 206 M214 206 L246 206" stroke-width="4"/>')
    # 'M308 120 L276 168' left the pulley and stopped in open paper, and on
    # the way it crossed the dashed link and closed a sliver at the wheel.
    # The dashed link already carries lever-to-pulley, so the stub is deleted
    # rather than re-aimed: one rope, not one rope and a loose end.
    pulley = ('<circle cx="330" cy="120" r="22"/>'
              '<path d="M330 142 L330 210" stroke-width="4"/>')
    bucket = '<path d="M306 210 L354 210 L346 254 L314 254 Z"/>'
    gear = ('<circle cx="412" cy="196" r="28"/>'
            + "".join(f'<path d="M{412 + 28 * math.cos(a)} '
                      f'{196 + 28 * math.sin(a)} '
                      f'L{412 + 40 * math.cos(a)} '
                      f'{196 + 40 * math.sin(a)}" stroke-width="4"/>'
                      for a in [i * 3.14159 / 3 for i in range(6)]))
    # ...to turn one page. The bracket used to start at x=392, 8 units INSIDE
    # the page's right edge, so it straddled the box it comes off; it starts
    # on the edge now.
    outcome = ('<path d="M400 288 L448 288 L448 246" stroke-width="4"/>'
               '<path d="M372 262 L400 262 L400 300 L372 300 Z"/>')
    return svg(ramp + ball + lever + pulley + bucket + gear + outcome
               + _dash("M280 176 q40 -44 50 -34"),
               w, 0.58, "23 46 474 274")


# --- is it still the same thing --------------------------------------------

@doodle("ship_of_theseus",
        "Every plank replaced. The pile beside it is also the ship.",
        ("figure", "scene"), ratio=0.62, figure="The ship of Theseus")
def ship_of_theseus(w=440):
    # Floor pass. Nothing touched the ground line at y=284: the hull hovered
    # 16 above it and the pile 26 to 32, so the line was decoration. Both land
    # on it now.
    # The seams were all drawn with the same -14 lean, which on a trapezoid
    # that narrows downward is backwards — and it put the first one's foot at
    # x=124, outside the hull's own bottom-left corner at 128. They now divide
    # deck and keel proportionally, so every seam ends inside the hull.
    hull = ('<path d="M90 176 L330 176 L292 284 L128 284 Z"/>'
            + "".join(f'<path d="M{90 + 240 * f:g} 176 L{128 + 164 * f:g} 284" '
                      f'stroke-width="3"/>' for f in (0.2, 0.4, 0.6, 0.8))
            + '<path d="M210 176 L210 74 M210 92 L282 122 L210 148"/>')
    pile = "".join(f'<path d="M{356 + i * 5} {284 - i * 15} '
                   f'L{436 - i * 4} {278 - i * 15}" stroke-width="5"/>'
                   for i in range(5))
    return svg(hull + pile + '<path d="M60 284 L440 284" stroke-width="4"/>',
               w, 0.62, "42 56 414 257")


# --- we over-value it because we built it ----------------------------------

@doodle("ikea_effect", "It is not level. He built it, so it is the best shelf.",
        ("figure", "scene", "person"), ratio=0.735, figure="IKEA effect")
def ikea_effect(w=340):
    # Floor pass. There was no ground line and three feet on three levels —
    # left upright 286, right 296, the man 314 — so he stood 18 to 28 below
    # the thing he is standing next to, on nothing. One floor at 314, with
    # both uprights carried down ALONG their own lean so the tilt survives.
    shelf = ('<path d="M60 124 L266 142 M64 200 L268 216 M70 272 L270 288"/>'
             '<path d="M62 116 L76 314 M262 134 L273 314" stroke-width="5"/>')
    # the splayed foot, re-anchored: it used to curl to y=290 off an upright
    # that ended at 286, which now lands it below the floor.
    wob = '<path d="M76 314 q-12 -4 -24 -2" stroke-width="3"/>'
    person = (_head(330, 188, 24, "happy")
              + '<path d="M330 212 L330 268 M330 224 L296 208 M330 224 L360 244 '
                'M330 268 L314 314 M330 268 L348 314"/>')
    return svg(shelf + wob + person
               + '<path d="M50 314 L370 314" stroke-width="4"/>',
               w, 0.80, "36 87 349 256")


# --- forcing reality to fit the model --------------------------------------

@doodle("procrustes", "The bed is correct. The guest is adjusted to fit it.",
        ("figure", "scene", "failure"), ratio=0.62, figure="Procrustes' bed")
def procrustes(w=440):
    # Floor pass. The guest lay 12 units ABOVE the mattress with clear paper
    # under him; he now rests on it. The cut mark overshot the mattress by 18
    # instead of stopping on the frame. The bed legs ended in mid-air in a box
    # that runs to y=316, with no floor anywhere.
    bed = ('<path d="M90 190 L390 190 L390 214 L90 214 Z"/>'
           '<path d="M104 214 L104 272 M376 214 L376 272 '
           'M90 190 L90 128 M390 190 L390 140" stroke-width="5"/>')
    guest = ('<circle cx="146" cy="170" r="20"/>'
             '<path d="M164 180 L352 180" stroke-width="5"/>'
             '<path d="M352 180 L378 170 M352 180 L378 190" stroke-width="4"/>')
    marks = _dash("M352 156 L352 214", 3)
    saw = ('<path d="M372 104 L410 104" stroke-width="5"/>'
           + "".join(f'<path d="M{372 + i * 8} 104 L{376 + i * 8} 112" '
                     f'stroke-width="3"/>' for i in range(5)))
    return svg(bed + guest + marks + saw
               + '<path d="M78 272 L402 272" stroke-width="4"/>',
               w, 0.62, "60 80 380 236")


# --- do not remove what you have not understood ----------------------------

@doodle("chestertons_fence",
        "A fence in a field, a crowbar, and nobody asking why it is there.",
        ("figure", "scene"), ratio=0.726, figure="Chesterton's Fence")
def chestertons_fence(w=420):
    # Floor pass. All three posts stopped at y=272 over a ground line at 288
    # while the figure's feet reached 292 and crossed it — 16 units of air
    # under a fence standing in a field. And the rails overshot the outer
    # posts by 16 at each end, which reads as broken-off rail rather than as a
    # fence; they stop on the posts now.
    fence = ('<path d="M120 130 L120 288 M188 126 L188 288 M256 130 L256 288" '
             'stroke-width="5"/>'
             '<path d="M116 164 L260 160 M116 214 L260 210" stroke-width="5"/>')
    person = (_head(340, 168, 22, "flat")
              + '<path d="M340 190 L340 244 M340 200 L306 216 M340 200 L370 214 '
                'M340 244 L324 292 M340 244 L358 292"/>')
    bar = '<path d="M300 220 L266 252 M266 252 L250 248" stroke-width="5"/>'
    q = f'<text x="200" y="88" font-size="52" fill="{INK}" stroke="none">?</text>'
    return svg(fence + person + bar + q
               + '<path d="M70 288 L400 288" stroke-width="4"/>',
               w, 0.64, "50 40 369 268")


# --- the evidence was there and got rejected -------------------------------

@doodle("cassandra", "Right, early, and ignored. Those are three separate things.",
        ("figure", "scene", "failure"), ratio=0.552, figure="Cassandra")
def cassandra(w=420):
    speaker = (_head(110, 150, 26, "flat")
               + '<path d="M110 176 L110 240 M110 190 L158 168 M110 190 L76 216 '
                 'M110 240 L92 296 M110 240 L130 296"/>')
    words = "".join(_dash(f"M170 {y} L266 {y - 12}", 3)
                    for y in (140, 166, 192))
    # The bar was drawn to the circle's full radius at a y where the circle is
    # only 21.6 wide, so both ends poked through the outline. Pulled to +/-20,
    # where the stroke's round cap lands on the rim instead of past it.
    crowd = "".join(
        f'<circle cx="{x}" cy="176" r="22"/>'
        f'<path d="M{x - 20} 172 L{x + 20} 172" stroke-width="4"/>'
        f'<path d="M{x} 198 L{x} 252 M{x} 252 L{x - 16} 296 '
        f'M{x} 252 L{x + 16} 296"/>'
        for x in (320, 386))
    return svg(speaker + words + crowd
               + '<path d="M60 296 L420 296" stroke-width="4"/>',
               w, 0.66, "30 88 420 232")



# --- effort that never gets ahead ------------------------------------------

@doodle("red_queen", "Running hard. The scenery has not moved.",
        ("figure", "scene", "failure"), ratio=0.855, figure="The Red Queen's race")
def red_queen(w=360):
    belt = ('<path d="M70 288 L310 288" stroke-width="6"/>'
            '<circle cx="86" cy="288" r="16"/><circle cx="294" cy="288" r="16"/>'
            '<path d="M310 288 L310 200 L282 200" stroke-width="4"/>')
    # Floor pass. The feet ended at y=268 and 262 over a belt at 288, so he
    # ran 20 to 26 units above the treadmill he is supposed to be on. Both
    # land on the belt now, between its two rollers.
    runner = (_head(176, 150, 24, "flat")
              + '<path d="M176 174 L172 226 M176 186 L212 168 M176 186 L142 204 '
                'M172 226 L144 288 M172 226 L204 288"/>')
    scenery = "".join(_dash(f"M{x} 96 L{x + 34} 62 L{x + 68} 96", 3)
                      for x in (60, 250))
    return svg(scenery + runner + belt, w, 1.082, "38 40 326 279")


# --- the exception that was always possible --------------------------------

@doodle("black_swan", "Every swan was white until the day one was not.",
        ("figure", "data", "signal"), ratio=0.352)
def black_swan(w=460):
    def bird(x, fill):
        f = f' fill="{INK}"' if fill else ""
        return (f'<path d="M{x} 210 q-28 -4 -28 -34 q0 -40 50 -40 q50 0 50 40 '
                f'q0 30 -26 34 Z"{f}/>'
                f'<path d="M{x + 50} 148 q6 -48 34 -50 q24 -2 24 20 q0 16 -18 18" '
                f'stroke-width="5"{f}/>'
                f'<circle cx="{x + 100}" cy="104" r="3.5" fill="{PAPER if fill else INK}" '
                f'stroke="none"/>')
    birds = "".join(bird(x, False) for x in (40, 150, 260))
    return svg(birds + bird(370, True)
               + '<path d="M20 226 L500 226" stroke-width="4"/>',
               w, 0.50, "-9 74 529 186")


# --- efficiency that increased consumption ---------------------------------

@doodle("jevons_paradox",
        "The engine uses half the coal. The yard has twice the coal.",
        ("figure", "diagram", "data"), ratio=0.62, figure="Jevons paradox")
def jevons_paradox(w=440):
    engine = ('<path d="M70 180 L190 180 L190 268 L70 268 Z"/>'
              '<circle cx="100" cy="292" r="22"/><circle cx="162" cy="292" r="22"/>'
              '<path d="M118 180 L118 130 L150 130 L150 180"/>'
              + _dash("M134 126 q-16 -34 8 -50", 3))
    # Floor pass. The ground line started at x=240 and the engine lives at
    # 70..190, so there was no ground under it at all while its wheels hung to
    # y=314; and both heaps floated 25 to 29 ABOVE the line they did reach.
    # One line at 314, where the wheels already sit, and the coal dropped onto
    # it. Rows go 30 apart instead of 26: at 26 the r=13 circles were exactly
    # tangent row to row and fused into a mesh of diamond-shaped holes.
    before = "".join(f'<circle cx="{270 + (i % 3) * 30}" cy="{301 - (i // 3) * 30}" '
                     f'r="13"/>' for i in range(3))
    after = "".join(f'<circle cx="{370 + (i % 4) * 28}" cy="{301 - (i // 4) * 30}" '
                    f'r="13"/>' for i in range(12))
    return svg(engine + before + after
               + '<path d="M60 314 L470 314" stroke-width="4"/>',
               w, 0.62, "42 61 449 277")


# --- confident because you have not met the edges --------------------------

@doodle("dunning_kruger",
        "Certainty highest where the evidence is thinnest.",
        ("figure", "diagram", "data"), ratio=0.658, figure="Dunning–Kruger",
        accent=True)
def dunning_kruger(w=420):
    # RED pass. The accent drew the entire curve — the whole data of the chart
    # — while the axes and the peak line, which are the furniture, were the
    # black. That is the rule exactly inverted. The curve is ink now and the
    # one red mark is a ring on the peak at (127,87), the mark the drawing is
    # judging, which it lands on.
    # ENDS. The curve started 16 clear of the y-axis and stopped at (388,142)
    # in mid-air — inside the words "day five hundred", whose cap band runs
    # y 134..148. It now starts on the axis and runs to x=400 where the x-axis
    # ends, and the label moves up to 118, clear by 24.
    axes = ('<path d="M80 60 L80 270 L400 270" stroke-width="5"/>')
    curve = ('<path d="M80 108 q50 -46 82 8 q28 46 60 96 q36 62 84 8 '
             'q34 -38 94 -78" stroke-width="6"/>')
    peak = _dash("M128 88 L128 270", 3)
    ring = f'<circle cx="127" cy="87" r="20" stroke="{ACCENT}" stroke-width="5"/>'
    return svg(axes + curve + peak + ring
               + _label(128, 58, "day one") + _label(346, 118, "day five hundred"),
               w, 0.62, "41 28 398 262")


# --- doing the obvious thing to a problem that is not obvious --------------

@doodle("gordian_knot", "The knot had a rule. The sword did not care.",
        ("figure", "object"), ratio=0.92, figure="The Gordian knot")
def gordian_knot(w=300):
    # Two overlapping blobs is not a knot. A knot is crossings, and a crossing
    # needs over-and-under: a paper-coloured knockout under the strand behind.
    def strand(d, sw=7):
        return (f'<path d="{d}" stroke="{PAPER}" stroke-width="{sw + 12}"/>'
                f'<path d="{d}" stroke-width="{sw}"/>')
    # Construction pass. Strands 1 and 3 used to be separate paths whose free
    # ends sat 44 units apart on the left, and the sword's knockout then chopped
    # strand 3's tail into a 37-unit hook connected to nothing. They are now one
    # path through that corner, which removes the orphan and two of the free
    # ends. The remaining ends are strand 2's, and routing those out would mean
    # redrawing the knot rather than repairing it.
    knot = (strand("M270 228 q-8 42 -62 52 q-62 12 -96 -34 q-16 -22 -22 -40 "
                   "q-22 -78 56 -78 q78 0 78 62 q0 50 -56 50")
            + strand("M240 152 q46 -8 46 56 q0 64 -66 64 q-66 0 -66 -60")
            + strand("M162 130 q-40 60 6 108"))
    sword = (f'<path d="M50 348 L286 106" stroke="{PAPER}" stroke-width="20"/>'
             f'<path d="M50 348 L286 106" stroke-width="8"/>'
             f'<path d="M40 330 L74 362" stroke-width="6"/>')
    return svg(knot + sword, w, 0.92, "9 80 323 297")


# --- what hangs over the whole thing ---------------------------------------

@doodle("damocles", "The seat is excellent. Look up.",
        ("figure", "scene", "failure"), ratio=1.798, figure="The sword of Damocles")
def damocles(w=300):
    # At stroke-width 7 on a 300px canvas the sword read as a small cross. It
    # is the subject of the figure, so it gets the space.
    # Construction pass. The blade's point was a separate V whose arms started
    # 16 units either side of the blade, so there was clear paper between the
    # blade's cap and the apex and it read as an arrowhead under a pole; the
    # tip now starts ON the blade's own width. The thread hung from nothing and
    # now hangs from a ceiling line. The chair stood on nothing in a viewBox
    # that runs to y=440, and the back's right upright died exactly on the seat
    # box's top edge, which the turbulence filter smears into a straddle — it
    # now runs through to the seat's underside and continues as the rear leg.
    ceiling = '<path d="M124 18 L220 18" stroke-width="5"/>'
    thread = _dash("M172 18 L172 70", 3)
    sword = ('<path d="M172 70 L172 252" stroke-width="10"/>'
             '<path d="M120 100 L224 100" stroke-width="8"/>'
             '<path d="M165 248 L172 292 L179 248" stroke-width="8"/>')
    chair = ('<path d="M84 330 L260 330 L260 358 L84 358 Z"/>'
             '<path d="M84 330 L84 234 L106 234 L106 358" stroke-width="6"/>'
             '<path d="M106 358 L106 424 M244 358 L244 424" stroke-width="6"/>'
             '<path d="M80 424 L268 424" stroke-width="5"/>')
    return svg(ceiling + thread + sword + chair, w, 1.24, "57 -1 246 444")


# --- the same effort, forever ----------------------------------------------

@doodle("sisyphus", "The slope is the job. There is no top.",
        ("figure", "scene", "failure"), ratio=0.72, figure="Sisyphus")
def sisyphus(w=400):
    # Floor pass, and this one was the worst of them: the slope is the ground,
    # and it ran straight THROUGH both bodies. At the rock's x the line sat 7.5
    # units below centre and bisected it; at the head's x it cut the lower face;
    # the two feet hung in mid-air 13 and 101 units BELOW the same line, so the
    # figure straddled its own floor. The rock is now tangent to the slope — its
    # centre is exactly 46 off the line — and both feet land on the line
    # (surface y at x=100 is 266, at x=118 is 254). Arms end on the rock's rim
    # instead of inside it.
    slope = '<path d="M50 300 L360 90" stroke-width="6"/>'
    rock = '<circle cx="174" cy="160" r="46"/>'
    person = (_head(96, 158, 20, "flat")
              + '<path d="M96 178 L104 220 M98 192 L132 178 M98 192 L139 190 '
                'M104 220 L100 266 M104 220 L118 254"/>')
    back = _dash("M196 106 q40 -14 58 -28", 3)
    return svg(slope + rock + person + back, w, 0.72, "13 60 385 276")


# --- head in the sand ------------------------------------------------------

@doodle("ostrich",
        "Ostriches do not actually do this — they are turning eggs in a "
        "ground nest. The idiom is the point, not the bird.",
        ("figure", "scene", "failure"), ratio=0.76)
def ostrich(w=340):
    # The head has to be UNDER the sand line or the drawing says nothing at
    # all. The sand is filled with paper and painted over the neck.
    body = ('<ellipse cx="210" cy="180" rx="74" ry="58"/>'
            '<path d="M180 236 L172 302 M236 236 L246 302" stroke-width="5"/>'
            '<path d="M154 302 L188 302 M224 302 L258 302" stroke-width="4"/>'
            '<path d="M276 154 q38 -18 48 6 q-28 16 -46 12" stroke-width="4"/>')
    neck = '<path d="M148 200 q-58 44 -54 116" stroke-width="6"/>'
    sand = (f'<path d="M30 276 q56 -30 104 -8 q30 14 56 4 q54 -26 140 -6 '
            f'L330 336 L30 336 Z" fill="{PAPER}"/>'
            f'<path d="M30 276 q56 -30 104 -8 q30 14 56 4 q54 -26 140 -6" '
            f'stroke-width="5"/>')
    return svg(body + neck + sand, w, 1.082, "15 100 330 252")


# --- the gift you carried in yourself --------------------------------------

@doodle("trojan_horse", "You opened the gate for it. That was the mechanism.",
        ("figure", "scene"), ratio=0.72)
def trojan_horse(w=400):
    horse = ('<path d="M120 268 q-10 -84 60 -84 q76 0 80 62 q2 22 -14 22 L134 268 Z"/>'
             '<path d="M186 190 q6 -60 44 -62 q28 -2 28 26 q0 20 -22 22"/>'
             '<path d="M240 130 L232 106 L256 120 M258 130 L272 108 L272 132"/>'
             '<circle cx="222" cy="152" r="4" fill="#111111" stroke="none"/>'
             '<path d="M140 268 L140 290 M190 268 L190 290" stroke-width="4"/>'
             '<circle cx="140" cy="300" r="14"/><circle cx="196" cy="300" r="14"/>')
    gate = ('<path d="M300 320 L300 110 L400 110 L400 320" stroke-width="6"/>'
            '<path d="M300 176 L400 176 M300 244 L400 244" stroke-width="3"/>')
    return svg(horse + gate + '<path d="M60 320 L420 320" stroke-width="4"/>',
               w, 0.72, "43 76 393 283")


# --- nobody will say it ----------------------------------------------------

@doodle("emperors_clothes",
        "A full room agreeing, and one person who has not learned to yet.",
        ("figure", "scene", "failure"), ratio=0.611,
        figure="The emperor's new clothes")
def emperors_clothes(w=420):
    # Floor pass. Three different heights in one frame: the crowd's single body
    # stroke stopped at y=296 against a ground line at 336 and hung 40 units in
    # the air with no legs to land on, and the dais stopped at 320 and floated
    # 16. The dais now runs down to the floor and the crowd has legs that reach
    # it, so the whole cast shares one ground.
    dais = '<path d="M150 296 L290 296 L290 336 L150 336 Z"/>'
    emperor = (_head(220, 168, 26, "ok")
               + '<path d="M220 194 L220 250 M220 206 L186 224 M220 206 L254 224 '
                 'M220 250 L204 296 M220 250 L238 296"/>'
               + '<path d="M198 242 L242 242 L242 268 L198 268 Z"/>')
    crowd = "".join(f'<circle cx="{x}" cy="230" r="18"/>'
                    f'<path d="M{x} 248 L{x} 300 M{x} 258 L{x - 24} 240 '
                    f'M{x} 258 L{x + 24} 240 M{x} 300 L{x - 14} 336 '
                    f'M{x} 300 L{x + 14} 336"/>' for x in (80, 130, 360))
    child = ('<circle cx="304" cy="262" r="15"/>'
             '<path d="M304 277 L304 310 M304 284 L272 270 M304 310 L292 336 '
             'M304 310 L316 336" stroke-width="4"/>')
    return svg(dais + emperor + crowd + child
               + '<path d="M50 336 L400 336" stroke-width="4"/>',
               w, 0.70, "20 105 411 251")

# --- the thing everyone can see and nobody names ---------------------------

@doodle("elephant_in_the_room",
        "An elephant wedged into the room, pressing on all four walls.",
        ("figure", "scene", "failure"), ratio=1.0)
def elephant_in_the_room(w=360):
    """Attempt four. The first two drew a meeting table with an elephant near
    it, which read as an elephant standing on a table — the literal noun, and
    the exact failure the module docstring warns about. Attempt three drew the
    room correctly and a shapeless blob inside it.

    The animal is now the silhouette from `blind_elephant`, which already reads
    as an elephant, translated into the box. Reusing a shape that works beats
    redrawing one that might."""
    ele = ('<g transform="translate(-6,86)">'
           '<path d="M150 230 q-14 -86 76 -92 q104 -8 122 62 q8 60 -34 66 '
           'L160 268 q-16 -12 -10 -38 Z"/>'
           '<ellipse cx="222" cy="172" rx="34" ry="42"/>'
           '<circle cx="176" cy="178" r="5" fill="#111111" stroke="none"/>'
           '<path d="M190 266 L190 316 M244 268 L244 316 M300 262 L300 314 '
           'M342 254 L342 308" stroke-width="6"/>'
           '</g>')
    # Trunk and tail have to breach the walls, or it reads as a well-packed
    # crate rather than as something too big for the room.
    trunk = ('<path d="M146 292 q-52 20 -58 76 q-4 40 28 42 q26 2 26 -26" '
             'stroke-width="6"/>')
    tail = '<path d="M342 348 q40 8 34 52" stroke-width="5"/>'
    front = '<path d="M90 170 L350 170 L350 430 L90 430 Z" stroke-width="5"/>'
    back = ('<path d="M162 104 L422 104 L422 364" stroke-width="5"/>'
            '<path d="M162 104 L162 364 L422 364" stroke-width="4" '
            'stroke-dasharray="12 10"/>')
    edges = ('<path d="M90 170 L162 104 M350 170 L422 104 M350 430 L422 364" '
             'stroke-width="5"/>'
             '<path d="M90 430 L162 364" stroke-width="4" '
             'stroke-dasharray="12 10"/>')
    # Cartoon pressure marks: the convention that reads as squeezed, not big.
    press = ('<path d="M196 150 L196 130 M248 152 L248 132 M300 156 L300 136 '
             'M366 244 L390 244 M368 286 L392 286 M62 386 L38 386" '
             'stroke-width="4"/>')
    return svg(ele + trunk + tail + front + back + edges + press,
               w, 1.0, "20 83 430 430")


# --- what each blind man says he is holding ------------------------------
#
# Post 10. One slide per account, so the reader meets the snake, the tree and
# the fan before they are told it is one animal. Each drawn from a searched
# reference rather than from memory, per the rule set 2026-10-06.

@doodle("snake_coiled",
        "A snake in one long S, head raised, tongue out. What the trunk feels "
        "like if the trunk is all you have hold of.",
        ("figure", "object"), ratio=0.60,
        ref="searched 'simple snake doodle line drawing', 2026-10-09. The "
            "construction everyone uses: an oval head, a body of two opposed "
            "curves, a forked tongue. The forked tongue is what stops a thick "
            "S-stroke reading as a rope or a hose.")
def snake_coiled(w=280):
    body = ('<path d="M38 136 q48 -60 98 -22 q48 36 92 -36" stroke-width="16" '
            'fill="none" stroke-linecap="round"/>')
    head = '<ellipse cx="238" cy="72" rx="22" ry="16"/>'
    tongue = ('<path d="M259 70 L280 62 M259 74 L280 82" stroke-width="3.5"/>')
    eye = '<circle cx="243" cy="64" r="3.4" fill="#111111" stroke="none"/>'
    return svg(body + head + tongue + eye, w, 0.60, "19 39 272 162")


@doodle("tree_plain",
        "A tree: one straight trunk, one round canopy. What the leg feels "
        "like if the leg is all you have hold of.",
        ("figure", "object"), ratio=1.433,
        ref="searched 'simple tree doodle line drawing trunk canopy', "
            "2026-10-09. Canopy as one lumpy closed shape over a straight "
            "trunk with a flared base. The flare is what separates a tree from "
            "a lollipop at feed size.")
def tree_plain(w=200):
    canopy = ('<path d="M104 152 q-72 -2 -66 -56 q-12 -48 42 -54 '
              'q18 -42 64 -22 q56 -14 60 42 q26 34 -14 62 q-32 34 -86 28 Z" '
              f'fill="{PAPER}"/>')
    trunk = ('<path d="M92 150 L88 232 q-18 4 -26 14 L148 246 '
             'q-10 -12 -28 -14 L116 150 Z" '
             f'fill="{PAPER}" stroke-width="5"/>')
    return svg(canopy + trunk + '<path d="M28 246 L176 246" stroke-width="4"/>',
               w, 1.433, "14 -18 214 305")


@doodle("fan_open",
        "An open folding fan, ribs radiating from the pivot. What the ear "
        "feels like if the ear is all you have hold of.",
        ("figure", "object"), ratio=1.082,
        ref="searched 'folding hand fan doodle line drawing', 2026-10-09. "
            "Every reference builds it the same way: a semicircular guide with "
            "ribs radiating from a pivot, plus a short handle below the pivot. "
            "Without the ribs it is a semicircle, which reads as a bowl.")
def fan_open(w=240):
    px, py = 120, 176
    p0, c, p2 = (40, 96), (120, 30), (200, 96)

    def at(t):
        u = 1 - t
        return (u * u * p0[0] + 2 * u * t * c[0] + t * t * p2[0],
                u * u * p0[1] + 2 * u * t * c[1] + t * t * p2[1])

    leaf = (f'<path d="M{px} {py} L{p0[0]} {p0[1]} Q{c[0]} {c[1]} '
            f'{p2[0]} {p2[1]} Z" fill="{PAPER}" stroke-width="5"/>')
    ribs = "".join(f'<path d="M{px} {py} L{at(t)[0]:.0f} {at(t)[1]:.0f}" '
                   f'stroke-width="3"/>' for t in (0.2, 0.4, 0.6, 0.8))
    fold = (f'<path d="M{px - 40} {py - 42} Q{px} {py - 76} {px + 40} '
            f'{py - 42}" stroke-width="3"/>')
    handle = (f'<path d="M{px - 7} {py} L{px - 7} {py + 28} '
              f'q7 8 14 0 L{px + 7} {py} Z" stroke-width="4"/>')
    return svg(leaf + ribs + fold + handle, w, 1.082, "22 14 196 212")
