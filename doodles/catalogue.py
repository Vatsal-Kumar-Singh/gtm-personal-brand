"""The drawings themselves. Add freely — the registry keeps them findable.

Tag vocabulary, kept small on purpose:
  person · object · diagram · scene · marginalia · data · signal · failure
"""
from __future__ import annotations

from . import ACCENT, INK, PAPER, doodle, svg


# --- shared parts ----------------------------------------------------------

def _head(x: int, y: int, r: int = 30, mood: str = "ok",
          hair: bool = True) -> str:
    """A face. mood: ok | flat | sad | happy | none

    Three hairs, because that is the one detail that says Wimpy Kid rather than
    generic stick figure. `hair=False` for the few drawings whose viewBox has no
    room above the head."""
    mouth = {
        "ok": f'<path d="M{x - 13} {y + 13} q13 11 26 0" stroke-width="4"/>',
        "happy": f'<path d="M{x - 16} {y + 10} q16 18 32 0" stroke-width="4"/>',
        "flat": f'<path d="M{x - 13} {y + 15} L{x + 13} {y + 15}" stroke-width="4"/>',
        "sad": f'<path d="M{x - 13} {y + 18} q13 -11 26 0" stroke-width="4"/>',
        "none": "",
    }[mood]
    tuft = "" if not hair else (
        f'<path d="M{x - 11} {y - r + 5} L{x - 16} {y - r - 13} '
        f'M{x + 1} {y - r} L{x + 2} {y - r - 18} '
        f'M{x + 12} {y - r + 4} L{x + 18} {y - r - 12}" stroke-width="4"/>')
    return (f'<circle cx="{x}" cy="{y}" r="{r}"/>{tuft}'
            f'<circle cx="{x - 10}" cy="{y - 6}" r="3.5" fill="{INK}" stroke="none"/>'
            f'<circle cx="{x + 10}" cy="{y - 6}" r="3.5" fill="{INK}" stroke="none"/>'
            f'{mouth}')


def _body(x: int, y: int, arms: str = "down") -> str:
    """Torso and limbs from the chin down. y is the top of the neck."""
    a = {
        "down": f'M{x} {y + 18} L{x - 34} {y + 46} M{x} {y + 18} L{x + 34} {y + 46}',
        "up": f'M{x} {y + 18} L{x - 34} {y - 14} M{x} {y + 18} L{x + 34} {y - 14}',
        "shrug": f'M{x} {y + 16} L{x - 32} {y + 4} L{x - 38} {y + 30} '
                 f'M{x} {y + 16} L{x + 32} {y + 4} L{x + 38} {y + 30}',
        "point": f'M{x} {y + 18} L{x - 30} {y + 48} M{x} {y + 16} L{x + 44} {y - 4}',
    }[arms]
    return (f'<path d="M{x} {y} L{x} {y + 76}"/>'
            f'<path d="{a}"/>'
            f'<path d="M{x} {y + 76} L{x - 26} {y + 124} '
            f'M{x} {y + 76} L{x + 26} {y + 124}"/>')


# --- people ----------------------------------------------------------------

@doodle("person", "A human being. Has a face, so can take a meeting.",
        ("person",), ratio=1.35)
def person(w=170):
    return svg(_head(80, 50) + _body(80, 80), w, 1.35, "15 -8 130 228")


@doodle("person_shrug", "Nobody knows. Palms up.", ("person", "failure"), ratio=1.3)
def person_shrug(w=180):
    return svg(_head(84, 50, mood="flat") + _body(84, 80, "shrug"),
               w, 1.3, "19 -8 130 228")


@doodle("person_point", "Look at this one thing.", ("person",), ratio=1.3)
def person_point(w=190):
    return svg(_head(74, 50) + _body(74, 80, "point"), w, 1.3, "14 -8 152 228")


@doodle("person_eureka", "The moment it lands.", ("person",), ratio=1.4)
def person_eureka(w=190):
    return svg(f'<path d="M84 8 L84 -6 M52 18 L42 4 M116 18 L126 4" stroke-width="4"/>'
               + _head(84, 52, mood="happy") + _body(84, 82, "up"),
               w, 1.4, "18 -17 134 237")


@doodle("person_tired", "Five months of this.", ("person", "failure"), ratio=1.3)
def person_tired(w=180):
    return svg(f'<path d="M62 40 L76 46 M106 40 L92 46" stroke-width="4"/>'
               + f'<circle cx="84" cy="50" r="30"/>'
               + f'<path d="M70 68 q14 -8 28 0" stroke-width="4"/>'
               + _body(84, 80), w, 1.3, "24 10 120 210")


@doodle("same_crowd", "Four people holding the same list. Nobody looks different.",
        ("person", "scene", "failure"), ratio=0.36)
def same_crowd(w=620):
    figs = []
    for x in (40, 190, 340, 490):
        figs.append(
            _head(x + 40, 58, 28, "flat") +
            f'<path d="M{x + 40} 86 L{x + 40} 150"/>'
            f'<path d="M{x + 40} 150 L{x + 20} 196 M{x + 40} 150 L{x + 60} 196"/>'
            f'<path d="M{x + 40} 100 L{x + 8} 120 L{x + 8} 106"/>'
            f'<rect x="{x + 52}" y="96" width="58" height="76" rx="4"/>'
            f'<path d="M{x + 62} 116 L{x + 100} 114 M{x + 62} 134 L{x + 100} 132 '
            f'M{x + 62} 152 L{x + 88} 150" stroke-width="3"/>')
    return svg("".join(figs), w, 0.36, "-48 -17 755 243")


# --- objects ---------------------------------------------------------------

@doodle("llc_box", "A crate with a company name on it and nowhere to put a face.",
        ("object", "signal"), ratio=0.75)
def llc_box(w=280):
    return svg(f'<path d="M32 78 L196 70 L206 196 L38 204 Z"/>'
               f'<path d="M32 78 L58 44 L220 36 L206 70"/>'
               f'<path d="M206 70 L220 36 L232 160 L206 196"/>'
               f'<text x="118" y="132" font-family="Hand" font-size="54" '
               f'fill="{INK}" stroke="none" text-anchor="middle">LLC</text>'
               f'<path d="M96 168 L136 166" stroke-width="4"/>',
               w, 0.75, "0 19 242 202")


@doodle("docs", "A filing. Public, structured, and nobody has opened it.",
        ("object", "signal"), ratio=1.05)
def docs(w=210):
    return svg(f'<path d="M44 40 L150 34 L186 72 L190 196 L50 206 Z"/>'
               f'<path d="M150 34 L152 74 L190 72"/>'
               f'<path d="M70 100 L164 96 M70 124 L164 120 M70 148 L130 145" '
               f'stroke-width="4"/>', w, 1.05, "16 20 190 200")


@doodle("filing_public", "A public filing nobody has opened. The stamp says so.",
        ("object", "signal", "scene"), ratio=0.72)
def filing_public(w=440):
    return svg(f'<path d="M40 46 L206 38 L250 86 L256 268 L48 280 Z"/>'
               f'<path d="M206 38 L208 90 L256 86"/>'
               f'<path d="M78 130 L222 124 M78 160 L222 154 M78 190 L180 185 '
               f'M78 220 L200 215" stroke-width="4"/>'
               f'<rect x="252" y="96" width="176" height="74" rx="8" '
               f'transform="rotate(-9 340 133)"/>'
               f'<text x="340" y="150" font-family="Hand" font-size="46" '
               f'fill="{INK}" stroke="none" text-anchor="middle" '
               f'transform="rotate(-9 340 133)">PUBLIC</text>'
               f'<path d="M300 228 q30 -10 34 16 q4 26 -24 28" stroke-width="4"/>'
               f'<circle cx="306" cy="296" r="4" fill="{INK}" stroke="none"/>',
               w, 0.72, "19 19 442 317")


@doodle("cabinet", "The registry. Somebody already filled this in for you.",
        ("object", "signal"), ratio=1.1)
def cabinet(w=210):
    return svg(f'<path d="M36 30 L196 24 L200 214 L40 222 Z"/>'
               f'<path d="M38 88 L198 82 M39 148 L199 142" stroke-width="4"/>'
               f'<path d="M100 58 L136 56 M102 118 L138 116 M104 178 L140 176" '
               f'stroke-width="6"/>', w, 1.1, "19 13 197 221")


@doodle("drawer_name", "The registry with one drawer open and a name coming out.",
        ("object", "signal", "scene"), ratio=0.62)
def drawer_name(w=430):
    return svg(f'<path d="M32 40 L206 32 L210 250 L36 260 Z"/>'
               f'<path d="M34 108 L208 100" stroke-width="4"/>'
               f'<path d="M96 72 L142 70 M100 196 L146 194" stroke-width="6"/>'
               f'<path d="M35 112 L232 104 L240 174 L36 182 Z" fill="{PAPER}"/>'
               f'<path d="M232 104 L262 118 L268 186 L240 174"/>'
               f'<path d="M284 96 L410 88 L414 178 L288 186 Z"/>'
               f'<text x="350" y="128" font-family="Hand" font-size="34" '
               f'fill="{INK}" stroke="none" text-anchor="middle">PRINCIPAL</text>'
               f'<path d="M306 150 L394 145 M306 166 L364 162" stroke-width="4"/>'
               f'<path d="M246 140 q20 -8 34 -4" stroke-width="3" '
               f'stroke-dasharray="6 8"/>', w, 0.62, "14 13 436 265")


@doodle("envelope", "A cold email. One of very many.", ("object",), ratio=0.68)
def envelope(w=220):
    return svg(f'<rect x="28" y="44" width="212" height="142" rx="6"/>'
               f'<path d="M28 52 L134 132 L240 52"/>', w, 0.68, "16 30 236 170")


@doodle("inbox_pile", "The inbox everyone is writing into.", ("object", "failure"),
        ratio=0.72)
def inbox_pile(w=280):
    return svg(f'<rect x="30" y="140" width="220" height="70" rx="6"/>'
               f'<rect x="48" y="96" width="184" height="48" rx="5"/>'
               f'<rect x="64" y="56" width="152" height="44" rx="5" '
               f'transform="rotate(-4 140 78)"/>'
               f'<path d="M96 178 L184 176" stroke-width="4"/>',
               w, 0.72, "18 40 244 184")


@doodle("stamp_public", "PUBLIC. That is the entire insight.",
        ("object", "signal"), ratio=0.6)
def stamp_public(w=250):
    return svg(f'<rect x="22" y="30" width="248" height="96" rx="10" '
               f'transform="rotate(-7 146 78)"/>'
               f'<text x="146" y="96" font-family="Hand" font-size="52" '
               f'fill="{INK}" stroke="none" text-anchor="middle" '
               f'transform="rotate(-7 146 78)">PUBLIC</text>',
               w, 0.6, "-12 3 317 149")


@doodle("nametag", "A badge that is probably right. Probably is the caveat.",
        ("object", "data"), ratio=0.58)
def nametag(w=380):
    # The label has to fit inside its own badge; at 28px it ran off both ends.
    return svg(f'<rect x="40" y="52" width="250" height="150" rx="10"/>'
               f'<path d="M40 100 L290 100" stroke-width="4"/>'
               f'<text x="165" y="80" font-family="Hand" font-size="21" '
               f'fill="{INK}" stroke="none" text-anchor="middle" '
               f'letter-spacing="1">REGISTERED PRINCIPAL</text>'
               f'<path d="M72 138 L258 134 M72 170 L206 166" stroke-width="4"/>'
               f'<path d="M330 92 q34 -34 60 -2 q22 28 -22 44 l-4 26" '
               f'stroke-width="5"/>'
               f'<circle cx="362" cy="186" r="5" fill="{INK}" stroke="none"/>',
               w, 0.55, "20 29 394 192")


@doodle("clock", "Time spent. Usually too much of it.", ("object", "failure"),
        ratio=1.0)
def clock(w=180):
    return svg(f'<circle cx="110" cy="110" r="82"/>'
               f'<path d="M110 60 L110 112 L150 134"/>'
               f'<path d="M110 22 L110 34 M198 110 L186 110 M110 198 L110 186 '
               f'M22 110 L34 110" stroke-width="4"/>', w, 1.0, "13 12 195 195")


@doodle("coffee", "The afternoon this cost is not in anybody's estimate.", ("object", "marginalia"), ratio=0.82)
def coffee(w=150):
    return svg(f'<path d="M34 60 L44 168 q4 24 30 24 L110 192 q26 0 30 -24 '
               f'L150 60 Z"/><path d="M34 60 L150 60" stroke-width="4"/>'
               f'<path d="M152 86 q34 -6 36 24 q2 30 -32 30" stroke-width="4"/>'
               f'<path d="M70 32 q8 -14 0 -26 M104 32 q8 -14 0 -26" '
               f'stroke-width="3"/>', w, 0.82, "19 -4 184 214")


# --- diagrams --------------------------------------------------------------

@doodle("funnel", "Wide in, narrow out. The shape of an honest number.",
        ("diagram", "data"), ratio=0.92)
def funnel(w=300):
    return svg(f'<path d="M28 34 L272 26 L186 150 L184 250 L124 232 L122 148 Z"/>'
               f'<path d="M62 78 L238 71" stroke-width="4"/>'
               f'<path d="M104 122 L196 118" stroke-width="4"/>',
               w, 0.92, "14 12 276 254")


@doodle("funnel_numbered",
        "A funnel with the attrition written on it, like a sum in the margin.",
        ("diagram", "data"), ratio=0.62, accent=True)
def funnel_numbered(w=620):
    return svg(f'<path d="M40 40 L400 30 L272 190 L270 330 L172 302 L170 188 Z"/>'
               f'<path d="M88 96 L352 87" stroke-width="4"/>'
               f'<path d="M146 152 L296 146" stroke-width="4"/>'
               f'<text x="430" y="72" font-family="Hand" font-size="56" '
               f'fill="{INK}" stroke="none">1,143 in</text>'
               f'<text x="430" y="150" font-family="Hand" font-size="56" '
               f'fill="{INK}" stroke="none">764 matched</text>'
               f'<text x="430" y="238" font-family="Hand" font-size="56" '
               f'fill="{INK}" stroke="none">475 usable</text>'
               f'<path d="M404 56 L424 58 M300 136 L424 136 M278 224 L424 224" '
               f'stroke-width="3" stroke-dasharray="7 9"/>'
               f'<path d="M176 352 q54 26 100 2" stroke-width="4"/>'
               f'<text x="196" y="416" font-family="Hand" font-size="62" '
               f'fill="{ACCENT}" stroke="none">41%</text>',
               w, 0.62, "-0 -2 828 445")


@doodle("arrow", "One thing leads to another.", ("diagram", "marginalia"),
        ratio=0.55)
def arrow(w=150):
    return svg(f'<path d="M20 60 q60 -22 140 2"/>'
               f'<path d="M132 34 L162 62 L128 80"/>', w, 0.55, "10 20 160 70")


@doodle("arrow_long", "The short way did not exist. This is the way.", ("diagram",), ratio=0.34)
def arrow_long(w=380):
    return svg(f'<path d="M20 70 q160 -46 330 4"/>'
               f'<path d="M318 40 L356 76 L312 92"/>', w, 0.34, "4 19 376 102")


@doodle("graph_flat", "Effort up, results flat.", ("diagram", "data", "failure"),
        ratio=0.72)
def graph_flat(w=300):
    return svg(f'<path d="M40 30 L40 200 L272 200" stroke-width="5"/>'
               f'<path d="M62 150 q46 -12 88 6 q50 20 106 -10" stroke-width="4"/>'
               f'<path d="M62 176 q60 -2 120 -4 q60 -2 106 -2" stroke-width="4" '
               f'stroke-dasharray="8 10"/>', w, 0.72, "20 11 277 207")


@doodle("graph_up", "It worked, and here is the shape of it.",
        ("diagram", "data"), ratio=0.72)
def graph_up(w=300):
    return svg(f'<path d="M40 30 L40 200 L272 200" stroke-width="5"/>'
               f'<path d="M62 176 q52 -8 96 -52 q42 -42 98 -70" stroke-width="4"/>'
               f'<path d="M232 44 L258 52 L250 78" stroke-width="4"/>',
               w, 0.72, "20 14 268 200")


@doodle("scale", "Two options, and the cost of each.", ("diagram",), ratio=0.78)
def scale(w=300):
    return svg(f'<path d="M150 40 L150 210 M96 214 L204 210" stroke-width="5"/>'
               f'<path d="M44 66 L256 54" stroke-width="4"/>'
               f'<path d="M44 66 L18 122 L74 118 Z"/>'
               f'<path d="M256 54 L232 108 L284 104 Z"/>', w, 0.78, "6 27 290 203")


@doodle("maze", "A route that exists but nobody has drawn.",
        ("diagram", "signal"), ratio=0.86)
def maze(w=280):
    return svg(f'<rect x="30" y="30" width="220" height="190" rx="4"/>'
               f'<path d="M30 84 L170 84 M100 84 L100 160 M100 160 L250 160 '
               f'M170 84 L170 30 M170 118 L212 118 M212 118 L212 220" '
               f'stroke-width="4"/>'
               f'<circle cx="62" cy="58" r="8" fill="{INK}" stroke="none"/>',
               w, 0.86, "18 18 244 214")


@doodle("chain", "Filing to entity to registry to a person.",
        ("diagram", "signal"), ratio=0.40)
def chain(w=700):
    def node(x, y, label, wd):
        return (f'<rect x="{x}" y="{y}" width="{wd}" height="74" rx="8"/>'
                f'<text x="{x + wd // 2}" y="{y + 48}" font-family="Hand" '
                f'font-size="36" fill="{INK}" stroke="none" '
                f'text-anchor="middle">{label}</text>')

    def arr(x, y, dx=52):
        return (f'<path d="M{x} {y} L{x + dx} {y}" stroke-width="4"/>'
                f'<path d="M{x + dx - 16} {y - 12} L{x + dx} {y} '
                f'L{x + dx - 16} {y + 12}" stroke-width="4"/>')
    return svg(
        node(20, 20, "FDD", 130) + arr(150, 57) +
        node(202, 20, "entity", 160) + arr(362, 57) +
        node(414, 20, "registry", 180) +
        '<path d="M504 94 q0 44 -40 46 L160 144" stroke-width="4"/>'
        '<path d="M176 132 L158 144 L176 156" stroke-width="4"/>' +
        node(20, 174, "a person", 180) + arr(200, 211) +
        node(252, 174, "enrich", 150) + arr(402, 211) +
        node(454, 174, "sequence", 190), w, 0.40, "-48 -10 758 288")


# --- scenes ----------------------------------------------------------------

@doodle("ask_the_box", "A person trying to talk to an entity. It has no mouth.",
        ("scene", "person", "failure"), ratio=0.50)
def ask_the_box(w=600):
    return svg(_head(76, 92, 34) +
               f'<path d="M76 126 L76 202 M76 144 L38 172 M76 144 L118 168 '
               f'M76 202 L52 250 M76 202 L104 250"/>'
               f'<path d="M150 74 q56 -16 118 -6" stroke-width="4"/>'
               f'<path d="M244 52 L272 70 L242 88" stroke-width="4"/>'
               f'<path d="M318 96 L470 88 L480 216 L326 226 Z"/>'
               f'<path d="M318 96 L342 62 L494 54 L480 88"/>'
               f'<path d="M480 88 L494 54 L506 182 L480 216"/>'
               f'<text x="398" y="152" font-family="Hand" font-size="52" '
               f'fill="{INK}" stroke="none" text-anchor="middle">LLC</text>'
               f'<path d="M368 186 L432 182" stroke-width="4"/>',
               w, 0.50, "-1 19 542 261")


@doodle("doors", "The same door, on three other buildings.",
        ("scene", "signal"), ratio=0.42)
def doors(w=640):
    def door(x, cap):
        return (f'<path d="M{x} 190 L{x} 76 q42 -46 84 0 L{x + 84} 190 Z"/>'
                f'<circle cx="{x + 66}" cy="140" r="6" fill="{INK}" stroke="none"/>'
                f'<text x="{x + 42}" y="230" font-family="Hand" font-size="32" '
                f'fill="{INK}" stroke="none" text-anchor="middle">{cap}</text>')
    return svg(door(40, "liquor") + door(230, "medical") + door(420, "trades"),
               w, 0.42, "-22 24 676 236")


@doodle("dead_end", "Confident, and walking into a wall.",
        ("scene", "person", "failure"), ratio=0.52)
def dead_end(w=420):
    return svg(_head(84, 62, 30) + _body(84, 92) +
               f'<path d="M256 20 L256 230" stroke-width="7"/>'
               f'<path d="M206 84 L236 70 M206 112 L236 106 M206 140 L236 142" '
               f'stroke-width="4"/>', w, 0.52, "15 2 277 241")


@doodle("needle", "The find was real. The search was not clever.",
        ("scene", "signal"), ratio=0.70)
def needle(w=300):
    return svg(f'<path d="M34 210 q60 -110 122 -96 q64 14 96 96 Z"/>'
               f'<path d="M62 190 q40 -60 76 -66 M104 202 q34 -70 74 -72" '
               f'stroke-width="3"/>'
               f'<path d="M172 88 L214 42" stroke-width="5"/>'
               f'<circle cx="218" cy="36" r="9"/>', w, 0.70, "14 15 272 208")


@doodle("thin_catch", "A wide net and almost nothing in it.",
        ("scene", "failure", "data"), ratio=0.72)
def thin_catch(w=340):
    # A net bag, wide at the rim and holding one fish. The first version drew a
    # cross-hatched cone that read as a funnel and lost the fish entirely.
    mesh = "".join(
        f'<path d="M{50 + i * 38} 70 q{6 - i * 2} 70 {-14 + i * 6} 120" '
        f'stroke-width="2.5"/>' for i in range(7))
    return svg(f'<path d="M30 64 q140 -34 282 0" stroke-width="6"/>'
               f'<path d="M30 64 q6 150 146 152 q140 -2 136 -152"/>'
               f'{mesh}'
               f'<path d="M64 108 q140 -22 214 0 M92 158 q100 -16 158 0" '
               f'stroke-width="2.5"/>'
               f'<path d="M126 176 q34 -22 62 0 q-28 24 -62 0 Z" stroke-width="5"/>'
               f'<path d="M188 176 L214 160 L214 192 Z" stroke-width="5"/>'
               f'<circle cx="146" cy="172" r="3.5" fill="{INK}" stroke="none"/>'
               f'<path d="M16 50 L40 62 M296 50 L272 62" stroke-width="4"/>',
               w, 0.68, "3 26 323 216")


@doodle("price_tag", "The data exists. Somebody already sells it.",
        ("object", "data"), ratio=0.66)
def price_tag(w=300):
    return svg(f'<path d="M96 34 L266 26 L272 156 L102 166 L42 102 Z"/>'
               f'<circle cx="92" cy="98" r="14"/>'
               f'<text x="190" y="112" font-family="Hand" font-size="50" '
               f'fill="{INK}" stroke="none" text-anchor="middle">$2,000</text>',
               w, 0.66, "28 14 259 166")


@doodle("pdf_to_table", "Documents in, a structured table out.",
        ("diagram", "signal"), ratio=0.52)
def pdf_to_table(w=520):
    docs = "".join(
        f'<path d="M{x} {y} L{x + 74} {y - 4} L{x + 98} {y + 20} L{x + 100} {y + 118} '
        f'L{x + 4} {y + 126} Z" fill="{PAPER}"/>'
        f'<path d="M{x + 74} {y - 4} L{x + 76} {y + 22} L{x + 98} {y + 20}"/>'
        for x, y in ((24, 60), (44, 44), (64, 28)))
    grid = ('<rect x="300" y="36" width="190" height="140" rx="4"/>'
            '<path d="M300 76 L490 76 M300 112 L490 112 M300 148 L490 148 '
            'M364 36 L364 176 M428 36 L428 176" stroke-width="3"/>')
    return svg(docs +
               '<path d="M196 106 L268 104" stroke-width="4"/>'
               '<path d="M252 92 L272 104 L252 118" stroke-width="4"/>' + grid,
               w, 0.52, "-24 1 562 207")


@doodle("duplicates", "The same operator, counted four times.",
        ("scene", "person", "failure"), ratio=0.44)
def duplicates(w=480):
    out = []
    for i, x in enumerate((40, 158, 276, 394)):
        out.append(_head(x, 62, 26, "flat"))
        out.append(f'<path d="M{x} 90 L{x} 150 M{x} 150 L{x - 20} 190 '
                   f'M{x} 150 L{x + 20} 190 M{x} 108 L{x - 26} 132 '
                   f'M{x} 108 L{x + 26} 132"/>')
        if i:
            # lighter and tighter than the first pass, which buried the figures
            out.append(f'<path d="M{x - 30} 44 L{x + 30} 178 M{x + 30} 44 '
                       f'L{x - 30} 178" stroke="{ACCENT}" stroke-width="3.5" '
                       f'opacity="0.85"/>')
    return svg("".join(out), w, 0.44, "-32 -3 529 214")


@doodle("merge_cards", "Two spellings, one person — decided, not guessed.",
        ("diagram", "signal"), ratio=0.52)
def merge_cards(w=470):
    def card(x, y, tilt):
        return (f'<g transform="rotate({tilt} {x + 60} {y + 40})">'
                f'<rect x="{x}" y="{y}" width="120" height="80" rx="6"/>'
                f'<path d="M{x + 16} {y + 34} L{x + 104} {y + 30} '
                f'M{x + 16} {y + 56} L{x + 80} {y + 52}" stroke-width="3"/></g>')
    return svg(card(20, 20, -5) + card(20, 130, 4) +
               '<path d="M152 62 q46 26 46 66 q0 40 -46 64" stroke-width="4" '
               'stroke-dasharray="8 9"/>'
               '<rect x="250" y="84" width="150" height="92" rx="6"/>'
               '<path d="M268 122 L382 118 M268 146 L344 142" stroke-width="3"/>'
               '<path d="M206 128 L242 128" stroke-width="4"/>'
               '<path d="M228 116 L246 128 L228 140" stroke-width="4"/>',
               w, 0.52, "-2 -2 420 242")


@doodle("tier_bins", "Sorted by size. Most of it does not qualify.",
        ("diagram", "data"), ratio=0.60)
def tier_bins(w=540):
    def bin_(x, cap, fill, label):
        dots = "".join(
            f'<circle cx="{x + 22 + (i % 3) * 26}" cy="{158 - (i // 3) * 24}" '
            f'r="7" fill="{INK}" stroke="none"/>' for i in range(fill))
        return (f'<path d="M{x} 60 L{x + 110} 60 L{x + 98} 180 L{x + 12} 180 Z"/>'
                f'{dots}'
                f'<text x="{x + 55}" y="212" font-family="Hand" font-size="30" '
                f'fill="{INK}" stroke="none" text-anchor="middle">{cap}</text>'
                f'<text x="{x + 55}" y="42" font-family="Hand" font-size="26" '
                f'fill="{INK}" stroke="none" text-anchor="middle">{label}</text>')
    return svg(bin_(20, "625", 3, "A") + bin_(170, "1,574", 6, "B") +
               bin_(330, "11,878", 9, "out"),
               w, 0.60, "-11 8 492 225")


@doodle("receipt_free", "The same dataset, at no data spend.",
        ("object", "data"), ratio=1.05, accent=True)
def receipt_free(w=230):
    return svg(f'<path d="M40 24 L196 24 L196 226 L172 210 L148 226 L124 210 '
               f'L100 226 L76 210 L52 226 L40 214 Z"/>'
               f'<path d="M64 70 L172 68 M64 100 L172 98 M64 130 L140 128" '
               f'stroke-width="3"/>'
               f'<path d="M64 162 L172 160" stroke-width="4"/>'
               f'<text x="150" y="200" font-family="Hand" font-size="62" '
               f'fill="{ACCENT}" stroke="none" text-anchor="end">$0</text>',
               w, 1.05, "24 12 190 226")


@doodle("tool_vs_work",
        "The tool everyone picks, next to the work nobody posts about.",
        ("scene", "person", "signal"), ratio=0.44)
def tool_vs_work(w=680):
    # left: a clean app with one big button. right: the actual job.
    app = ('<rect x="18" y="56" width="196" height="150" rx="10"/>'
           '<path d="M18 92 L214 92" stroke-width="4"/>'
           f'<circle cx="38" cy="74" r="5" fill="{INK}" stroke="none"/>'
           f'<circle cx="56" cy="74" r="5" fill="{INK}" stroke="none"/>'
           f'<circle cx="74" cy="74" r="5" fill="{INK}" stroke="none"/>'
           '<rect x="66" y="122" width="100" height="46" rx="12"/>'
           f'<text x="116" y="154" font-family="Hand" font-size="30" '
           f'fill="{INK}" stroke="none" text-anchor="middle">SEND</text>'
           '<path d="M150 176 L150 212 L160 202 L170 220 L178 214 L168 198 '
           'L182 196 Z" stroke-width="4"/>')
    divider = ('<path d="M248 30 L248 268" stroke-width="3" '
               'stroke-dasharray="10 12"/>')
    cabinet = ('<path d="M300 72 L428 66 L434 258 L306 266 Z"/>'
               '<path d="M302 126 L430 120" stroke-width="4"/>'
               '<path d="M352 98 L386 96 M356 218 L390 216" stroke-width="5"/>'
               f'<path d="M303 130 L470 122 L476 182 L305 190 Z" fill="{PAPER}"/>'
               # files in the drawer: an empty white box read as a blank shape
               + "".join(f'<path d="M{x} {134 - (x - 320) // 28} L{x + 3} '
                         f'{184 - (x - 320) // 28}" stroke-width="3"/>'
                         for x in (322, 350, 378, 406, 434))
               + f'<path d="M458 112 L462 168" stroke-width="3"/>'
               '<path d="M470 122 L494 134 L500 194 L476 182"/>')
    papers = "".join(
        f'<g transform="rotate({r} {x + 22} {y + 16})">'
        f'<rect x="{x}" y="{y}" width="46" height="34" rx="3" fill="{PAPER}"/>'
        f'<path d="M{x + 8} {y + 13} L{x + 36} {y + 11} '
        f'M{x + 8} {y + 23} L{x + 30} {y + 21}" stroke-width="2.5"/></g>'
        for x, y, r in ((286, 26, -18), (350, 16, 12), (452, 40, -9),
                        (300, 218, 14)))
    person = (_head(596, 96, 30) +
              '<path d="M596 126 L596 196 M596 196 L574 244 M596 196 L620 244"/>'
              '<path d="M596 142 L520 166"/>'
              '<path d="M596 142 L646 104"/>'
              f'<rect x="628" y="46" width="76" height="56" rx="5" fill="{PAPER}"/>'
              '<path d="M640 68 L692 65 M640 84 L676 81" stroke-width="3"/>')
    return svg(app + divider + cabinet + papers + person,
               w, 0.44, "-58 -21 839 319")


@doodle("filing_full_of_people",
        "A public document whose lines of text are the people themselves.",
        ("scene", "person", "signal"), ratio=0.70, accent=True)
def filing_full_of_people(w=520):
    """The joke is that the filing is not *about* your customers — it is a
    list of them, one per line, with a name beside each.

    Second pass: the first was a tidy 2x4 grid of faceless figures, which read
    as an icon set. A register has rows — a person, then their entry — and the
    figures need faces or they are not people.
    """
    doc = (f'<path d="M22 14 L388 6 L452 72 L460 404 L30 416 Z" fill="{PAPER}"/>'
           '<path d="M388 6 L392 78 L452 72"/>')

    def entry(y, arms, tilt, line_to):
        r = 15
        x = 88
        return (
            f'<g transform="rotate({tilt} {x} {y})">'
            f'<circle cx="{x}" cy="{y}" r="{r}"/>'
            f'<circle cx="{x - 5}" cy="{y - 3}" r="2.4" fill="{INK}" stroke="none"/>'
            f'<circle cx="{x + 5}" cy="{y - 3}" r="2.4" fill="{INK}" stroke="none"/>'
            f'<path d="M{x - 6} {y + 6} q6 5 12 0" stroke-width="2.5"/>'
            f'<path d="M{x} {y + r} L{x} {y + r + 30}"/>'
            f'<path d="M{x} {y + r + 9} L{x - 20} {y + r + arms} '
            f'M{x} {y + r + 9} L{x + 20} {y + r + (18 - arms)}" stroke-width="4"/>'
            f'<path d="M{x} {y + r + 30} L{x - 15} {y + r + 54} '
            f'M{x} {y + r + 30} L{x + 15} {y + r + 54}" stroke-width="4"/></g>'
            # the entry beside them: a name, then a shorter second line
            f'<path d="M140 {y + 2} L{line_to} {y - 2}" stroke-width="5"/>'
            f'<path d="M140 {y + 28} L{line_to - 70} {y + 24}" stroke-width="3"/>')

    rows = (entry(104, 22, -4, 388) + entry(196, 8, 3, 356)
            + entry(288, 18, -2, 402))
    # a ring you would actually draw: loose, overshooting, gone round twice
    ringed = (f'<path d="M52 196 q4 -54 92 -58 q170 -10 268 2 q54 8 50 46 '
              f'q-6 42 -66 46 q-176 10 -268 -2 q-72 -10 -76 -34" '
              f'stroke="{ACCENT}" stroke-width="6"/>'
              f'<path d="M66 176 q28 -34 100 -36 q168 -8 258 6 q40 8 38 38" '
              f'stroke="{ACCENT}" stroke-width="4" opacity=".75"/>')
    stamp = ('<g transform="rotate(-8 336 366)">'
             f'<rect x="252" y="340" width="168" height="54" rx="8" fill="{PAPER}"/>'
             f'<text x="336" y="378" font-family="Hand" font-size="38" '
             f'fill="{INK}" stroke="none" text-anchor="middle">PUBLIC</text></g>')
    return svg(doc + rows + stamp + ringed, w, 0.80, "-2 -14 486 449")


@doodle("streetlight_search",
        "Searching under the lamp because the light is better there.",
        ("scene", "person", "failure", "signal"), ratio=0.56)
def streetlight_search(w=700):
    """The streetlight effect - `kb/10-figurative-register.md` §1. Oldest form
    is Nasreddin, who loses his ring indoors and searches the courtyard
    'because there is much more light out here'. Here the lit ground is the
    database everyone queries; the filing sits just outside it."""
    # pole pushed to the left edge of the pool: centred, it ran through the
    # searcher's back
    lamp = ('<path d="M56 22 L140 18 L154 56 L42 60 Z"/>'
            '<path d="M98 60 L102 292" stroke-width="7"/>'
            '<path d="M72 298 L132 294" stroke-width="7"/>'
            '<path d="M74 38 L122 36" stroke-width="3"/>')
    pool = (f'<path d="M42 60 L10 248 L312 242 L154 56 Z" fill="{PAPER}" '
            f'opacity=".34" stroke="none"/>'
            f'<ellipse cx="164" cy="256" rx="152" ry="30" fill="{PAPER}" '
            f'opacity=".5"/>'
            '<ellipse cx="164" cy="256" rx="152" ry="30" stroke-width="3" '
            'stroke-dasharray="11 13"/>')
    # Big enough to carry the scene. Earlier passes drew him at a third of this
    # and he read as a small animal sitting in a puddle.
    # Inside the pool, facing away from the filing. An earlier pass put him
    # right of the light crawling toward the document, which inverts the joke:
    # the point is that he is searching where it is lit, not where it is.
    searcher = ('<circle cx="196" cy="184" r="36"/>'
                f'<circle cx="184" cy="180" r="4" fill="{INK}" stroke="none"/>'
                f'<circle cx="207" cy="178" r="4" fill="{INK}" stroke="none"/>'
                '<path d="M182 202 q16 12 32 -3" stroke-width="3.5"/>'
                '<path d="M226 200 Q274 224 320 230"/>'
                '<path d="M234 212 L218 264"/>'
                '<path d="M320 230 L338 264 L300 274"/>'
                '<path d="M202 266 q18 -10 34 0" stroke-width="3"/>')
    filing = (f'<path d="M496 96 L636 88 L676 130 L682 272 L502 282 Z" '
              f'fill="{PAPER}"/>'
              '<path d="M636 88 L638 134 L682 130"/>'
              '<path d="M528 168 L650 162 M528 198 L650 192 M528 228 L606 223" '
              'stroke-width="4"/>'
              '<g transform="rotate(-8 586 254)">'
              f'<rect x="518" y="232" width="136" height="44" rx="7" '
              f'fill="{PAPER}"/>'
              f'<text x="586" y="264" font-family="Hand" font-size="30" '
              f'fill="{INK}" stroke="none" text-anchor="middle">PUBLIC</text></g>')
    return svg(pool + lamp + searcher + filing, w, 0.56, "-23 -13 760 341")


@doodle("name_in_the_filing",
        "Your customer's name, already printed in a public document.",
        ("scene", "person", "signal"), ratio=0.52, accent=True)
def name_in_the_filing(w=660):
    # The page is filled, not outlined. On a coloured cover an unfilled
    # document is transparent, and the accent ring inside it went red-on-red
    # and disappeared — which killed the only element that carried the point.
    doc = (f'<path d="M42 26 L268 18 L322 70 L330 286 L50 296 Z" fill="{PAPER}"/>'
           '<path d="M268 18 L272 74 L330 70"/>'
           '<path d="M78 108 L292 102 M78 200 L292 194" stroke-width="4"/>')
    # the one line that matters, ringed the way you would ring it by hand
    hit = ('<path d="M92 152 L268 146" stroke-width="4"/>'
           f'<path d="M74 156 q118 -28 220 -8 q24 24 -8 36 q-114 18 -214 4 '
           f'q-20 -20 2 -32" stroke="{ACCENT}" stroke-width="6"/>')
    stamp = ('<g transform="rotate(-8 196 258)">'
             f'<rect x="118" y="232" width="156" height="52" rx="8" '
             f'fill="{PAPER}"/>'
             f'<text x="196" y="270" font-family="Hand" font-size="36" '
             f'fill="{INK}" stroke="none" text-anchor="middle">PUBLIC</text></g>')
    person = (_head(556, 96, 32) +
              '<path d="M556 128 L556 204 M556 204 L530 254 M556 204 L584 254"/>'
              '<path d="M556 148 L600 176"/>'
              # the pointing arm reaches for the ringed line, not the page
              '<path d="M556 146 L406 168"/>'
              '<path d="M428 154 L402 169 L428 182" stroke-width="4"/>')
    return svg(doc + stamp + hit + person, w, 0.52, "1 -8 655 327")


@doodle("needle_in_paper",
        "Buried in records, holding up the one usable name.",
        ("scene", "person", "data"), ratio=0.70)
def needle_in_paper(w=380):
    stacks = "".join(
        f'<rect x="{x}" y="{y}" width="72" height="16" rx="3" '
        f'transform="rotate({r} {x + 36} {y + 8})"/>'
        for x, y, r in ((22, 214, -4), (30, 194, 3), (24, 174, -2),
                        (248, 216, 5), (240, 196, -3), (252, 176, 2)))
    return svg(stacks +
               _head(186, 92, 32) +
               '<path d="M186 124 L186 196 M186 196 L162 244 M186 196 L212 244"/>'
               '<path d="M186 142 L140 176"/>'
               '<path d="M186 140 L226 70"/>'
               f'<rect x="206" y="18" width="80" height="54" rx="5" fill="{PAPER}"/>'
               '<path d="M218 40 L272 37 M218 56 L254 53" stroke-width="3"/>',
               w, 0.70, "6 -9 332 277")


@doodle("magnifier_row", "Checking one row against the record.",
        ("diagram", "signal"), ratio=0.66)
def magnifier_row(w=300):
    return svg('<rect x="24" y="48" width="200" height="140" rx="5"/>'
               '<path d="M24 88 L224 88 M24 128 L224 128 M90 48 L90 188 '
               'M158 48 L158 188" stroke-width="3"/>'
               f'<path d="M26 90 L222 90 L222 126 L26 126 Z" fill="{PAPER}"/>'
               '<path d="M36 108 L80 106 M102 108 L146 106 M170 108 L212 106" '
               'stroke-width="4"/>'
               '<circle cx="196" cy="140" r="52" stroke-width="6"/>'
               '<path d="M234 178 L272 216" stroke-width="8"/>',
               w, 0.66, "10 35 280 201")


@doodle("walds_bomber",
        "Where the returning planes were hit — and the two places they weren't.",
        ("diagram", "data", "failure"), ratio=0.72, accent=True)
def walds_bomber(w=560):
    """Wald, WWII: armour where the returning bombers are NOT hit, because the
    ones hit there did not come back. Dots are the damage you can see; the
    ringed zones are the ones the data cannot show you."""
    fuselage = ('<path d="M280 40 q34 34 36 104 L322 330 q2 54 -30 76 '
                'q-32 -22 -30 -76 L266 144 q2 -70 34 -104 Z" '
                f'fill="{PAPER}" transform="translate(20,0)"/>')
    wing_l = ('<path d="M286 176 L96 252 L100 292 L288 254 Z" '
              f'fill="{PAPER}"/>')
    wing_r = ('<path d="M334 176 L524 252 L520 292 L332 254 Z" '
              f'fill="{PAPER}"/>')
    tail_l = ('<path d="M292 330 L196 372 L198 400 L294 374 Z" '
              f'fill="{PAPER}"/>')
    tail_r = ('<path d="M328 330 L424 372 L422 400 L326 374 Z" '
              f'fill="{PAPER}"/>')
    engines = "".join(
        f'<rect x="{x}" y="{y}" width="52" height="30" rx="12" '
        f'fill="{PAPER}"/>' for x, y in ((150, 248), (212, 226),
                                         (360, 226), (422, 248)))
    # damage on the ones that made it home
    # Dots must fall OUTSIDE the rings and off the engines — the first pass put
    # damage inside the zones marked as never-hit, which says the opposite.
    # The engine rings were also rx=66, which left a 24px strip of outboard wing
    # for the damage to sit in. Each ring must also CONTAIN both engines on its
    # side — one that clips an engine reads as a smudge, not as a marked zone.
    hits = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}" '
                   f'stroke="none"/>' for x, y in (
        (104, 270), (122, 264),                     # outer left wing
        (516, 270), (498, 264),                     # outer right wing
        (306, 234), (308, 280), (310, 310),         # fuselage
        (230, 380), (262, 372), (368, 372), (400, 380)))
    # the two places a returning plane is never hit
    clean = (f'<ellipse cx="300" cy="86" rx="54" ry="46" stroke="{ACCENT}" '
             f'stroke-width="5" stroke-dasharray="12 10"/>'
             f'<ellipse cx="207" cy="250" rx="69" ry="40" stroke="{ACCENT}" '
             f'stroke-width="5" stroke-dasharray="12 10"/>'
             f'<ellipse cx="417" cy="250" rx="69" ry="40" stroke="{ACCENT}" '
             f'stroke-width="5" stroke-dasharray="12 10"/>')
    return svg(wing_l + wing_r + tail_l + tail_r + fuselage + engines
               + hits + clean, w, 0.72, "70 10 500 420")


@doodle("no_column_for_nothing",
        "A pipeline with a column for won and lost, and none for nothing happened.",
        ("diagram", "data", "failure", "signal"), ratio=0.64)
def no_column_for_nothing(w=660):
    """Survivorship bias as it actually shows up in a CRM. Wald's bomber is the
    famous picture of this idea and is worn through; a board with two columns
    and a heap on the floor is the same point, specific to the pipeline."""
    def card(x, y, tilt=0, wd=116):
        return (f'<g transform="rotate({tilt} {x + wd // 2} {y + 22})">'
                f'<rect x="{x}" y="{y}" width="{wd}" height="46" rx="5" '
                f'fill="{PAPER}"/>'
                f'<path d="M{x + 14} {y + 18} L{x + wd - 18} {y + 16} '
                f'M{x + 14} {y + 32} L{x + wd - 42} {y + 30}" stroke-width="3"/>'
                f'</g>')

    board = ('<rect x="34" y="18" width="560" height="232" rx="6"/>'
            '<path d="M314 18 L314 250" stroke-width="4"/>'
            '<path d="M34 78 L594 78" stroke-width="4"/>'
            f'<text x="174" y="60" font-family="Hand" font-size="38" '
            f'fill="{INK}" stroke="none" text-anchor="middle">WON</text>'
            f'<text x="454" y="60" font-family="Hand" font-size="38" '
            f'fill="{INK}" stroke="none" text-anchor="middle">LOST</text>')
    filed = (card(114, 100) + card(114, 160)
             + card(394, 100) + card(394, 160))
    # everything that never reached a column
    heap = "".join(card(x, y, tilt, 104) for x, y, tilt in (
        (60, 296, -7), (178, 288, 5), (296, 298, -3), (412, 290, 8),
        (110, 330, 4), (232, 336, -6), (354, 330, 3), (466, 338, -5),
        (168, 364, -2), (290, 368, 6), (404, 362, -4)))
    return svg(board + filed + heap, w, 0.64, "-26 -11 683 455")


# --- marginalia ------------------------------------------------------------

@doodle("circle_scribble", "Circled twice, because it matters.",
        ("marginalia", "data"), ratio=0.62, accent=True)
def circle_scribble(w=260):
    return svg(f'<path d="M132 22 q100 6 106 64 q6 58 -98 68 q-104 10 -116 -54 '
               f'q-12 -64 94 -78" stroke="{ACCENT}" stroke-width="5"/>'
               f'<path d="M140 34 q88 10 92 58 q4 48 -88 56 q-92 8 -100 -46" '
               f'stroke="{ACCENT}" stroke-width="4"/>', w, 0.62, "6 10 250 156")


@doodle("underline_hand", "A line drawn under it by hand, not by CSS.",
        ("marginalia",), ratio=0.13)
def underline_hand(w=340):
    return svg(f'<path d="M12 22 q92 -14 180 -2 q84 12 146 -4" stroke-width="5"/>',
               w, 0.13, "-54 -3 458 45")


@doodle("star", "Worth coming back to.", ("marginalia",), ratio=1.0)
def star(w=90):
    return svg(f'<path d="M60 12 L74 46 L112 50 L84 76 L92 112 L60 93 L28 112 '
               f'L36 76 L8 50 L46 46 Z" stroke-width="4"/>', w, 1.0, "0 4 120 116")


@doodle("cross_out", "Tried it. Did not work.", ("marginalia", "failure"),
        ratio=0.5, accent=True)
def cross_out(w=200):
    return svg(f'<path d="M18 26 q80 14 168 6 M20 44 q84 12 164 4" '
               f'stroke="{ACCENT}" stroke-width="5"/>', w, 0.5, "0 10 200 100")


@doodle("tick", "Checked it myself, which turned out to matter.", ("marginalia",), ratio=0.78)
def tick(w=110):
    return svg(f'<path d="M14 52 L44 82 L102 14" stroke-width="7"/>',
               w, 0.78, "0 0 116 92")


@doodle("exclaim", "The bit that surprised me.", ("marginalia",), ratio=1.7)
def exclaim(w=48):
    return svg(f'<path d="M24 10 L24 62" stroke-width="8"/>'
               f'<circle cx="24" cy="82" r="6" fill="{INK}" stroke="none"/>',
               w, 1.7, "6 0 40 96")


@doodle("question", "Nobody had asked this.", ("marginalia",), ratio=1.5)
def question(w=60):
    return svg(f'<path d="M12 28 q22 -28 44 -6 q18 22 -14 38 l-4 18" '
               f'stroke-width="6"/>'
               f'<circle cx="38" cy="96" r="6" fill="{INK}" stroke="none"/>',
               w, 1.5, "0 -0 69 107")


@doodle("tape", "Stuck in afterwards.", ("marginalia",), ratio=0.4)
def tape(w=170):
    return svg(f'<path d="M12 30 L158 16 L162 46 L16 60 Z" fill="{PAPER}" '
               f'stroke-width="3" stroke-dasharray="1 0" opacity="0.95"/>'
               f'<path d="M12 30 L158 16 L162 46 L16 60 Z" stroke-width="3"/>',
               w, 0.4, "0 6 172 66")
