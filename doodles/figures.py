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
    return svg(
        f'<circle cx="150" cy="150" r="118"/>{ticks}'
        f'<path d="M150 150 L150 76 M150 150 L204 184" stroke-width="7"/>'
        f'<circle cx="150" cy="150" r="8" fill="{INK}" stroke="none"/>'
        f'{crack}'
        f'<path d="M104 236 L184 244" stroke-width="4"/>',
        w, 1.0, "19 20 261 261")


# --- we copied the shape, not the mechanism -------------------------------

@doodle("cargo_cult",
        "A control tower of sticks and headphones of coconut. No plane comes.",
        ("figure", "scene", "failure"), ratio=0.86, figure="Cargo cult")
def cargo_cult(w=360):
    tower = ('<path d="M120 300 L146 150 M206 300 L180 150 '
             'M132 230 L194 230 M126 262 L200 262"/>'
             '<path d="M140 150 L186 150 L186 116 L140 116 Z"/>')
    aerial = '<path d="M163 116 L163 78 M146 88 L180 88" stroke-width="4"/>'
    figure = (_head(300, 214, 26, "ok")
              + '<path d="M300 240 L300 296 M300 254 L272 280 M300 254 L328 280 '
                'M300 296 L284 336 M300 296 L316 336"/>'
              # coconut halves over the ears, wired to nothing
              + '<circle cx="272" cy="214" r="14"/><circle cx="328" cy="214" r="14"/>'
              + '<path d="M272 200 q28 -20 56 0" stroke-width="4"/>')
    sky = _dash("M60 66 q90 -26 180 0", 4)
    return svg(tower + aerial + figure + sky
               + f'<path d="M60 340 L380 340" stroke-width="4"/>',
               w, 0.86, "34 39 373 321")


@doodle("potemkin_village",
        "A row of housefronts with nothing behind them, held up by props.",
        ("figure", "scene", "failure"), ratio=0.62, figure="A Potemkin village")
def potemkin_village(w=440):
    fronts = "".join(
        f'<path d="M{x} 210 L{x} 96 L{x + 46} 62 L{x + 92} 96 L{x + 92} 210"/>'
        f'<rect x="{x + 32}" y="140" width="30" height="70"/>'
        for x in (60, 172, 284))
    props = "".join(f'<path d="M{x} 210 L{x + 40} 150" stroke-width="4"/>'
                    for x in (110, 222, 334))
    return svg(fronts + props + '<path d="M40 210 L420 210"/>',
               w, 0.62, "23 37 412 216")


# --- the measure ate the thing it measured --------------------------------

@doodle("goodhart_gauge",
        "The dial pinned at maximum, and the thing it was measuring on the floor.",
        ("figure", "diagram", "data", "failure"), ratio=0.78,
        figure="Goodhart's law", accent=True)
def goodhart_gauge(w=380):
    dial = ('<path d="M70 200 a100 100 0 0 1 200 0" />'
            '<path d="M70 200 L270 200" stroke-width="4"/>'
            f'<path d="M170 200 L262 158" stroke="{ACCENT}" stroke-width="6"/>'
            f'<circle cx="170" cy="200" r="8" fill="{INK}" stroke="none"/>')
    ticks = "".join(f'<path d="M{170 + 82 * math.cos(a)} '
                    f'{200 - 82 * math.sin(a)} '
                    f'L{170 + 96 * math.cos(a)} '
                    f'{200 - 96 * math.sin(a)}" stroke-width="3"/>'
                    for a in [0.3, 0.9, 1.57, 2.25, 2.85])
    # The real thing, sagging, while the gauge reads full
    real = ('<path d="M300 130 L300 250 M300 250 L430 250" stroke-width="4"/>'
            '<path d="M310 160 q40 60 110 78"/>')
    return svg(dial + ticks + real, w, 0.78, "43 83 414 207")


@doodle("texas_sharpshooter",
        "Holes in the barn first, the target painted round them afterwards.",
        ("figure", "diagram", "data", "failure"), ratio=0.74,
        figure="Texas sharpshooter fallacy", accent=True)
def texas_sharpshooter(w=380):
    holes = [(130, 120), (300, 96), (188, 250), (250, 186), (268, 210),
             (240, 214), (262, 172), (96, 226), (330, 260)]
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}" '
                   f'stroke="none"/>' for x, y in holes)
    rings = "".join(f'<circle cx="252" cy="196" r="{r}" stroke="{ACCENT}" '
                    f'stroke-width="5"/>' for r in (28, 52))
    wall = ('<path d="M60 70 L370 70 L370 290 L60 290 Z" stroke-width="4"/>'
            '<path d="M60 130 L370 130 M60 190 L370 190 M60 250 L370 250" '
            'stroke-width="2" opacity=".35"/>')
    return svg(wall + dots + rings, w, 0.74, "40 50 350 260")


# --- everyone sees one part ------------------------------------------------

@doodle("blind_elephant",
        "Three hands on three parts of the same animal, describing three animals.",
        ("figure", "scene"), ratio=0.64, figure="The blind men and the elephant")
def blind_elephant(w=460):
    ele = ('<path d="M150 230 q-14 -86 76 -92 q104 -8 122 62 q8 60 -34 66 '
           'L160 268 q-16 -12 -10 -38 Z"/>'
           '<path d="M152 200 q-46 16 -40 66 q4 34 34 26 q22 -8 16 -44"/>'
           '<ellipse cx="222" cy="172" rx="34" ry="42"/>'
           '<path d="M188 266 L188 312 M240 268 L240 312 M300 260 L300 310 '
           'M340 252 L342 300"/>'
           '<circle cx="176" cy="178" r="5" fill="#111111" stroke="none"/>')
    hands = "".join(f'<circle cx="{x}" cy="{y}" r="17"/>'
                    f'<path d="M{x} {y + 17} L{x} {y + 46}" stroke-width="4"/>'
                    for x, y in ((128, 300), (244, 108), (348, 300)))
    return svg(ele + hands, w, 0.64, "61 72 459 292")


# --- good idea, nobody can execute it --------------------------------------

@doodle("belling_the_cat",
        "Everyone agrees the bell is the answer. Nobody is walking over there.",
        ("figure", "scene", "failure"), ratio=0.60, figure="Belling the cat")
def belling_the_cat(w=460):
    cat = ('<path d="M290 250 q0 -58 56 -58 q56 0 56 58 q0 24 -18 24 L308 274 '
           'q-18 0 -18 -24 Z"/>'
           '<path d="M300 200 L292 168 L322 188 M392 200 L400 168 L370 188"/>'
           '<circle cx="326" cy="228" r="4" fill="#111111" stroke="none"/>'
           '<circle cx="366" cy="228" r="4" fill="#111111" stroke="none"/>'
           '<path d="M402 268 q40 4 36 -34" stroke-width="4"/>')
    bell = ('<path d="M196 150 q0 -30 24 -30 q24 0 24 30 l6 18 L190 168 Z"/>'
            '<path d="M220 120 L220 108" stroke-width="4"/>'
            '<circle cx="220" cy="176" r="6"/>')
    mice = "".join(f'<path d="M{x} 286 q-16 0 -16 -14 q0 -16 20 -16 q20 0 20 16 '
                   f'q0 14 -16 14 Z"/><circle cx="{x + 16}" cy="262" r="6"/>'
                   for x in (70, 128))
    return svg(cat + bell + mice + _dash("M156 250 L282 250"),
               w, 0.60, "36 89 424 254")


# --- we kept going because we'd already paid ------------------------------

@doodle("sunk_cost",
        "Still digging, with the ladder right there.",
        ("figure", "scene", "failure"), ratio=0.80)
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
    return svg(hole + person + spade + ladder, w, 0.80, "20 110 340 210")


# --- the fix created the problem -------------------------------------------

@doodle("cobra_effect",
        "A bounty on cobras, and a shed out back where they are now bred.",
        ("figure", "scene", "failure"), ratio=0.70, figure="The cobra effect",
        accent=True)
def cobra_effect(w=400):
    poster = ('<path d="M60 70 L200 70 L200 190 L60 190 Z"/>'
              f'<path d="M78 104 L182 104 M78 130 L182 130" stroke="{ACCENT}" '
              f'stroke-width="5"/>'
              '<path d="M78 158 L150 158" stroke-width="4"/>')
    basket = ('<path d="M250 270 q0 -46 56 -46 q56 0 56 46 L346 300 L266 300 Z"/>'
              '<path d="M250 268 L362 268" stroke-width="4"/>')
    snakes = "".join(
        f'<path d="M{x} 224 q-4 -40 14 -54 q20 -16 34 4 q10 14 -4 24" '
        f'stroke-width="5"/><circle cx="{x + 46}" cy="196" r="4" '
        f'fill="{INK}" stroke="none"/>' for x in (268, 300))
    arrow = _dash("M208 132 q36 40 46 84")
    return svg(poster + arrow + snakes + basket
               + '<path d="M40 300 L380 300" stroke-width="4"/>',
               w, 0.70, "22 50 380 267")


# --- suppressing it spread it ----------------------------------------------

@doodle("streisand_effect",
        "One thing covered up, and everyone now looking at exactly that thing.",
        ("figure", "scene", "failure"), ratio=0.72, figure="Streisand effect",
        accent=True)
def streisand_effect(w=400):
    house = ('<path d="M150 260 L150 160 L220 112 L290 160 L290 260 Z"/>'
             '<rect x="200" y="206" width="40" height="54"/>')
    bar = f'<path d="M136 170 L304 170" stroke="{ACCENT}" stroke-width="22"/>'
    eyes = "".join(f'<path d="M{x - 24} {y} q24 -20 48 0 q-24 20 -48 0"/>'
                   f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}" stroke="none"/>'
                   for x, y in ((70, 96), (370, 96), (62, 226), (378, 222),
                                (218, 62)))
    return svg(house + bar + eyes + '<path d="M60 300 L380 300" stroke-width="4"/>',
               w, 0.72, "19 32 400 289")


# --- we killed the source to get the output --------------------------------

@doodle("golden_goose",
        "One egg a day was not a fast enough roadmap.",
        ("figure", "scene", "failure"), ratio=0.70,
        figure="The goose and the golden eggs")
def golden_goose(w=380):
    # The axe read as a flag on a pole, and the egg was hidden behind the bird.
    # Wedge head on a short haft, and the egg out front where it is the point.
    goose = ('<path d="M150 266 q-36 -6 -36 -48 q0 -54 68 -54 q68 0 68 54 '
             'q0 42 -36 48 Z"/>'
             '<path d="M216 188 q10 -68 46 -72 q32 -4 32 28 q0 24 -24 26"/>'
             '<circle cx="278" cy="128" r="4" fill="#111111" stroke="none"/>'
             '<path d="M292 142 L318 148 L292 158" stroke-width="4"/>'
             '<path d="M150 266 L148 296 M194 268 L192 296" stroke-width="4"/>')
    egg = '<ellipse cx="88" cy="284" rx="24" ry="30"/>'
    # A wedge on top of a vertical pole reads as a flag. An axe reads as an axe
    # when the haft is angled and the bit hangs off the SIDE of it with a
    # curved cutting edge.
    axe = ('<path d="M330 300 L398 150" stroke-width="8"/>'
           '<path d="M392 164 q44 -26 58 6 q-22 36 -62 30 q10 -18 4 -36 Z" '
           'stroke-width="6"/>')
    return svg(goose + egg + axe + '<path d="M50 314 L430 314" stroke-width="4"/>',
               w, 0.70, "33 88 435 247")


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
    return svg(tally + eggs + chick, w, 0.56, "34 68 426 237")


# --- we argued about the easy part -----------------------------------------

@doodle("bikeshed",
        "Two minutes on the reactor, ninety on the colour of the bike shed.",
        ("figure", "scene", "failure"), ratio=0.60, figure="Bikeshedding")
def bikeshed(w=460):
    reactor = ('<path d="M70 250 q0 -54 46 -54 q46 0 46 54 Z"/>'
               '<path d="M70 250 L162 250" stroke-width="4"/>'
               '<path d="M116 196 L116 174" stroke-width="3"/>')
    shed = ('<path d="M240 270 L240 160 L336 108 L432 160 L432 270 Z"/>'
            '<rect x="300" y="200" width="70" height="70"/>'
            '<path d="M240 160 L432 160" stroke-width="4"/>')
    chatter = "".join(
        f'<path d="M{x} {y} q-26 0 -26 -20 q0 -20 30 -20 q30 0 30 20 '
        f'q0 20 -26 20 l-12 14 Z" stroke-width="4"/>'
        for x, y in ((266, 84), (350, 62), (424, 88)))
    return svg(reactor + shed + chatter
               + '<path d="M50 270 L448 270" stroke-width="4"/>',
               w, 0.60, "13 3 480 289")


# --- destroyed by the thing we built ---------------------------------------

@doodle("icarus", "The wings worked. That was the problem.",
        ("figure", "scene", "failure"), ratio=0.92, figure="Icarus")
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
    ramp = '<path d="M50 96 L190 160" stroke-width="5"/>'
    ball = '<circle cx="64" cy="82" r="16"/>'
    lever = ('<path d="M180 176 L280 176" stroke-width="5"/>'
             '<path d="M230 176 L230 206 M214 206 L246 206" stroke-width="4"/>')
    pulley = ('<circle cx="330" cy="120" r="22"/>'
              '<path d="M330 142 L330 210" stroke-width="4"/>'
              '<path d="M308 120 L276 168" stroke-width="3"/>')
    bucket = '<path d="M306 210 L354 210 L346 254 L314 254 Z"/>'
    gear = ('<circle cx="412" cy="196" r="28"/>'
            + "".join(f'<path d="M{412 + 28 * math.cos(a)} '
                      f'{196 + 28 * math.sin(a)} '
                      f'L{412 + 40 * math.cos(a)} '
                      f'{196 + 40 * math.sin(a)}" stroke-width="4"/>'
                      for a in [i * 3.14159 / 3 for i in range(6)]))
    # ...to turn one page
    outcome = ('<path d="M392 288 L448 288 L448 246" stroke-width="4"/>'
               '<path d="M372 262 L400 262 L400 300 L372 300 Z"/>')
    return svg(ramp + ball + lever + pulley + bucket + gear + outcome
               + _dash("M190 160 L180 176") + _dash("M280 176 q40 -44 50 -34"),
               w, 0.58, "24 47 472 273")


# --- is it still the same thing --------------------------------------------

@doodle("ship_of_theseus",
        "Every plank replaced. The pile beside it is also the ship.",
        ("figure", "scene"), ratio=0.62, figure="The ship of Theseus")
def ship_of_theseus(w=440):
    hull = ('<path d="M90 176 L330 176 L292 268 L128 268 Z"/>'
            + "".join(f'<path d="M{x} 176 L{x - 14} 268" stroke-width="3"/>'
                      for x in (138, 186, 234, 282))
            + '<path d="M210 176 L210 74 M210 92 L282 122 L210 148"/>')
    pile = "".join(f'<path d="M{356 + i * 5} {258 - i * 15} '
                   f'L{436 - i * 4} {252 - i * 15}" stroke-width="5"/>'
                   for i in range(5))
    return svg(hull + pile + '<path d="M60 284 L440 284" stroke-width="4"/>',
               w, 0.62, "44 56 411 255")


# --- we over-value it because we built it ----------------------------------

@doodle("ikea_effect", "It is not level. He built it, so it is the best shelf.",
        ("figure", "scene", "person"), ratio=0.80, figure="IKEA effect")
def ikea_effect(w=340):
    shelf = ('<path d="M60 124 L266 142 M64 200 L268 216 M70 272 L270 288"/>'
             '<path d="M62 116 L74 286 M262 134 L272 296" stroke-width="5"/>')
    wob = '<path d="M74 286 q-14 12 -22 4" stroke-width="3"/>'
    person = (_head(330, 188, 24, "happy")
              + '<path d="M330 212 L330 268 M330 224 L296 208 M330 224 L360 244 '
                'M330 268 L314 314 M330 268 L348 314"/>')
    return svg(shelf + wob + person, w, 0.80, "38 89 342 251")


# --- forcing reality to fit the model --------------------------------------

@doodle("procrustes", "The bed is correct. The guest is adjusted to fit it.",
        ("figure", "scene", "failure"), ratio=0.62, figure="Procrustes' bed")
def procrustes(w=440):
    bed = ('<path d="M90 190 L390 190 L390 214 L90 214 Z"/>'
           '<path d="M104 214 L104 268 M376 214 L376 268 '
           'M90 190 L90 128 M390 190 L390 140" stroke-width="5"/>')
    guest = ('<circle cx="146" cy="168" r="20"/>'
             '<path d="M166 178 L352 178" stroke-width="5"/>'
             '<path d="M352 178 L376 166 M352 178 L376 190" stroke-width="4"/>')
    marks = _dash("M352 132 L352 232", 3)
    saw = ('<path d="M372 104 L410 104" stroke-width="5"/>'
           + "".join(f'<path d="M{372 + i * 8} 104 L{376 + i * 8} 112" '
                     f'stroke-width="3"/>' for i in range(5)))
    return svg(bed + guest + marks + saw, w, 0.62, "60 80 380 236")


# --- do not remove what you have not understood ----------------------------

@doodle("chestertons_fence",
        "A fence in a field, a crowbar, and nobody asking why it is there.",
        ("figure", "scene"), ratio=0.64, figure="Chesterton's Fence")
def chestertons_fence(w=420):
    fence = ('<path d="M120 130 L120 272 M188 126 L188 272 M256 130 L256 272" '
             'stroke-width="5"/>'
             '<path d="M104 164 L272 160 M104 214 L272 210" stroke-width="5"/>')
    person = (_head(340, 168, 22, "flat")
              + '<path d="M340 190 L340 244 M340 200 L306 216 M340 200 L370 214 '
                'M340 244 L324 292 M340 244 L358 292"/>')
    bar = '<path d="M300 220 L266 252 M266 252 L250 248" stroke-width="5"/>'
    q = f'<text x="200" y="88" font-size="52" fill="{INK}" stroke="none">?</text>'
    return svg(fence + person + bar + q
               + '<path d="M70 288 L400 288" stroke-width="4"/>',
               w, 0.64, "51 40 368 267")


# --- the evidence was there and got rejected -------------------------------

@doodle("cassandra", "Right, early, and ignored. Those are three separate things.",
        ("figure", "scene", "failure"), ratio=0.66, figure="Cassandra")
def cassandra(w=420):
    speaker = (_head(110, 150, 26, "flat")
               + '<path d="M110 176 L110 240 M110 190 L158 168 M110 190 L76 216 '
                 'M110 240 L92 296 M110 240 L130 296"/>')
    words = "".join(_dash(f"M170 {y} L266 {y - 12}", 3)
                    for y in (140, 166, 192))
    crowd = "".join(
        f'<circle cx="{x}" cy="176" r="22"/>'
        f'<path d="M{x - 22} 172 L{x + 22} 172" stroke-width="4"/>'
        f'<path d="M{x} 198 L{x} 252 M{x} 252 L{x - 16} 296 '
        f'M{x} 252 L{x + 16} 296"/>'
        for x in (320, 386))
    return svg(speaker + words + crowd
               + '<path d="M60 296 L420 296" stroke-width="4"/>',
               w, 0.66, "31 89 418 231")



# --- effort that never gets ahead ------------------------------------------

@doodle("red_queen", "Running hard. The scenery has not moved.",
        ("figure", "scene", "failure"), ratio=0.76, figure="The Red Queen's race")
def red_queen(w=360):
    belt = ('<path d="M70 288 L310 288" stroke-width="6"/>'
            '<circle cx="86" cy="288" r="16"/><circle cx="294" cy="288" r="16"/>'
            '<path d="M310 288 L310 200 L282 200" stroke-width="4"/>')
    runner = (_head(176, 150, 24, "flat")
              + '<path d="M176 174 L172 226 M176 186 L212 168 M176 186 L142 204 '
                'M172 226 L140 268 M172 226 L206 262"/>')
    scenery = "".join(_dash(f"M{x} 96 L{x + 34} 62 L{x + 68} 96", 3)
                      for x in (60, 250))
    return svg(scenery + runner + belt, w, 0.76, "38 40 325 278")


# --- the exception that was always possible --------------------------------

@doodle("black_swan", "Every swan was white until the day one was not.",
        ("figure", "data", "signal"), ratio=0.50)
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
               w, 0.50, "-9 74 528 186")


# --- efficiency that increased consumption ---------------------------------

@doodle("jevons_paradox",
        "The engine uses half the coal. The yard has twice the coal.",
        ("figure", "diagram", "data"), ratio=0.62, figure="Jevons paradox")
def jevons_paradox(w=440):
    engine = ('<path d="M70 180 L190 180 L190 268 L70 268 Z"/>'
              '<circle cx="100" cy="292" r="22"/><circle cx="162" cy="292" r="22"/>'
              '<path d="M118 180 L118 130 L150 130 L150 180"/>'
              + _dash("M134 126 q-16 -34 8 -50", 3))
    before = "".join(f'<circle cx="{270 + (i % 3) * 30}" cy="{250 - (i // 3) * 28}" '
                     f'r="13"/>' for i in range(3))
    after = "".join(f'<circle cx="{370 + (i % 4) * 28}" cy="{254 - (i // 4) * 26}" '
                    f'r="13"/>' for i in range(12))
    return svg(engine + before + after
               + '<path d="M240 292 L470 292" stroke-width="4"/>',
               w, 0.62, "48 63 441 273")


# --- confident because you have not met the edges --------------------------

@doodle("dunning_kruger",
        "Certainty highest where the evidence is thinnest.",
        ("figure", "diagram", "data"), ratio=0.62, figure="Dunning–Kruger",
        accent=True)
def dunning_kruger(w=420):
    axes = ('<path d="M80 60 L80 270 L400 270" stroke-width="5"/>')
    curve = (f'<path d="M96 108 q34 -46 66 8 q28 46 60 96 q36 62 84 8 '
             f'q34 -38 82 -78" stroke="{ACCENT}" stroke-width="6"/>')
    peak = _dash("M128 88 L128 270", 3)
    return svg(axes + curve + peak
               + _label(128, 58, "day one") + _label(346, 148, "day five hundred"),
               w, 0.62, "41 28 398 262")


# --- doing the obvious thing to a problem that is not obvious --------------

@doodle("gordian_knot", "The knot had a rule. The sword did not care.",
        ("figure", "object"), ratio=0.86, figure="The Gordian knot")
def gordian_knot(w=300):
    # Two overlapping blobs is not a knot. A knot is crossings, and a crossing
    # needs over-and-under: a paper-coloured knockout under the strand behind.
    def strand(d, sw=7):
        return (f'<path d="{d}" stroke="{PAPER}" stroke-width="{sw + 12}"/>'
                f'<path d="{d}" stroke-width="{sw}"/>')
    knot = (strand("M92 208 q-22 -78 56 -78 q78 0 78 62 q0 50 -56 50")
            + strand("M240 152 q46 -8 46 56 q0 64 -66 64 q-66 0 -66 -60")
            + strand("M112 246 q34 46 96 34 q54 -10 62 -52")
            + strand("M162 130 q-40 60 6 108"))
    sword = (f'<path d="M50 348 L286 106" stroke="{PAPER}" stroke-width="20"/>'
             f'<path d="M50 348 L286 106" stroke-width="8"/>'
             f'<path d="M40 330 L74 362" stroke-width="6"/>')
    return svg(knot + sword, w, 0.92, "9 80 323 297")


# --- what hangs over the whole thing ---------------------------------------

@doodle("damocles", "The seat is excellent. Look up.",
        ("figure", "scene", "failure"), ratio=0.92, figure="The sword of Damocles")
def damocles(w=300):
    # At stroke-width 7 on a 300px canvas the sword read as a small cross. It
    # is the subject of the figure, so it gets the space.
    thread = _dash("M172 24 L172 70", 3)
    sword = ('<path d="M172 70 L172 250" stroke-width="10"/>'
             '<path d="M120 100 L224 100" stroke-width="8"/>'
             '<path d="M156 250 L172 288 L188 250" stroke-width="8"/>')
    chair = ('<path d="M84 330 L260 330 L260 358 L84 358 Z"/>'
             '<path d="M84 330 L84 234 L106 234 L106 330" stroke-width="6"/>'
             '<path d="M102 358 L102 420 M244 358 L244 420" stroke-width="6"/>')
    return svg(thread + sword + chair, w, 1.24, "59 7 242 433")


# --- the same effort, forever ----------------------------------------------

@doodle("sisyphus", "The slope is the job. There is no top.",
        ("figure", "scene", "failure"), ratio=0.72, figure="Sisyphus")
def sisyphus(w=400):
    slope = '<path d="M50 300 L360 90" stroke-width="6"/>'
    rock = '<circle cx="222" cy="176" r="46"/>'
    person = (_head(158, 214, 22, "flat")
              + '<path d="M158 236 L146 286 M158 246 L192 214 M158 246 L190 232 '
                'M146 286 L114 314 M146 286 L170 320"/>')
    back = _dash("M240 128 q40 -14 58 -28", 3)
    return svg(slope + rock + person + back, w, 0.72, "13 60 385 276")


# --- head in the sand ------------------------------------------------------

@doodle("ostrich",
        "Ostriches do not actually do this — they are turning eggs in a "
        "ground nest. The idiom is the point, not the bird.",
        ("figure", "scene", "failure"), ratio=0.72)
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
    return svg(body + neck + sand, w, 0.76, "16 100 329 251")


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
               w, 0.72, "43 76 392 283")


# --- nobody will say it ----------------------------------------------------

@doodle("emperors_clothes",
        "A full room agreeing, and one person who has not learned to yet.",
        ("figure", "scene", "failure"), ratio=0.70,
        figure="The emperor's new clothes")
def emperors_clothes(w=420):
    dais = '<path d="M150 296 L290 296 L290 320 L150 320 Z"/>'
    emperor = (_head(220, 168, 26, "ok")
               + '<path d="M220 194 L220 250 M220 206 L186 224 M220 206 L254 224 '
                 'M220 250 L204 296 M220 250 L238 296"/>'
               + '<path d="M198 242 L242 242 L242 268 L198 268 Z"/>')
    crowd = "".join(f'<circle cx="{x}" cy="230" r="18"/>'
                    f'<path d="M{x} 248 L{x} 296 M{x} 258 L{x - 24} 240 '
                    f'M{x} 258 L{x + 24} 240"/>' for x in (80, 130, 360))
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
