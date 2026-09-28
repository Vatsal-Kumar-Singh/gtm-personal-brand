"""The doodle catalogue.

A registry of hand-drawn SVGs for the diary template. Each one is a function
that takes a width and returns an `<svg>` string, registered with tags and a
line saying what it actually depicts — so a deck can ask for "something that
means dead end" rather than remembering function names.

    from doodles import get, search, all_doodles

    get("llc_box")(280)          # the svg, 280px wide
    search("person")             # every doodle tagged person
    all_doodles()                # the whole catalogue, for the contact sheet

Browse them with:

    python render_doodle_sheet.py

Drawing rules, so the set stays coherent as it grows:

  * Black line only. Colour comes from the page, never from the doodle, with
    one exception: `accent=True` doodles may use the red for a single emphasis.
  * stroke-width 4-5 for structure, 3-4 for detail. Round caps and joins.
  * Deliberately a little wrong. Straight lines slightly off, boxes slightly
    out of square. A ruled page with perfect vector art on it stops reading as
    a notebook.
  * No fill except solid dots for eyes and a paper-coloured knockout where one
    shape must sit over another.
  * Draw the joke, not the object. A filing cabinet is furniture; a filing
    cabinet with a name coming out of the drawer is a point.
  * The hand is applied for you. `svg()` wraps every drawing in a turbulence
    filter, so do NOT hand-wobble coordinates as well — the two compound and
    the result reads as damaged.
  * Heads get three hairs. `_head(hair=False)` only where the viewBox has no
    room, and `tools/refit_viewboxes.py` will usually make the room instead.

THE VOICE, for `depicts` and for slide copy
-------------------------------------------
The motif is a kid's diary, so the register is deadpan first-person report —
someone writing down what happened, slightly aggrieved, not selling it. The
test: could this sentence be said out loud, flatly, by someone who is tired?

  yes   "A human being. Has a face, so can take a meeting."
  yes   "The afternoon this cost is not in anybody's estimate."
  yes   "One egg a day was not a fast enough roadmap."
  no    "Confirmed."                    — a label, not a sentence
  no    "Unlock exponential pipeline."  — selling
  no    "A filing cabinet."             — the object, not the point

Two moves carry most of it. **Understatement**: the bigger the failure, the
flatter the sentence. **The second clause that turns**: state the thing, then
add the part that costs you something — "Right, early, and ignored. Those are
three separate things."

`tools/doodle_gates.py` enforces the floor of this (a caption must be a
sentence, must not simply name the object). The rest is taste.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable

INK = "#111111"
ACCENT = "#b23a22"
PAPER = "#faf8eb"

_REGISTRY: dict[str, "Doodle"] = {}


@dataclass
class Doodle:
    name: str
    fn: Callable[..., str]
    depicts: str
    tags: tuple[str, ...] = ()
    ratio: float = 1.0          # height / width, for layout planning
    accent: bool = False        # uses the red for one emphasis
    # The kb/10 register entry this draws, verbatim, or "" for the drawings
    # that are machinery rather than figures. The byline skill tells you to
    # reach for a figure; without this link there was no way to get from the
    # figure it picked to a drawing of it.
    figure: str = ""

    def __call__(self, w: int | None = None) -> str:
        return self.fn(w) if w else self.fn()


def doodle(name: str, depicts: str, tags: tuple[str, ...] = (),
           ratio: float = 1.0, accent: bool = False, figure: str = ""):
    """Register a drawing under a name."""
    def wrap(fn: Callable[..., str]) -> Doodle:
        d = Doodle(name=name, fn=fn, depicts=depicts, tags=tuple(tags),
                   ratio=ratio, accent=accent, figure=figure)
        if name in _REGISTRY:
            raise ValueError(f"duplicate doodle name: {name!r}")
        _REGISTRY[name] = d
        return d
    return wrap


# The hand. Every path in the catalogue is geometrically perfect, and a ruled
# notebook page with perfect vector art on it stops reading as a notebook — the
# drawing rules said so from the start and nothing enforced it. A turbulence
# displacement roughens every stroke at once, coherently, instead of asking
# each drawing to be wonky by hand.
#
# WOBBLE is the displacement in viewBox UNITS, not pixels, so it has to be
# read against a ~400-unit viewBox. Compared at 0 / 3 / 5 / 7.5 against a
# stick figure, a diagram and a dense grid: at 7.5 the grid lines break up
# and the set reads as damaged rather than hand-drawn. 4.5 is the most hand
# the thinnest strokes in the catalogue survive.
WOBBLE = 4.5
_SEED = 0


def _hand(uid: str) -> str:
    """The roughening filter. `x/y/width/height` are oversized because a
    displacement map pushes ink outside the element's own box and the default
    filter region would clip it off."""
    return (f'<defs><filter id="{uid}" x="-12%" y="-12%" width="124%" '
            f'height="124%" filterUnits="objectBoundingBox">'
            f'<feTurbulence type="fractalNoise" baseFrequency="0.012" '
            f'numOctaves="2" seed="{_SEED}" result="n"/>'
            f'<feDisplacementMap in="SourceGraphic" in2="n" scale="{WOBBLE}" '
            f'xChannelSelector="R" yChannelSelector="G"/>'
            f'</filter></defs>')


def svg(body: str, w: int, ratio: float, vb: str) -> str:
    global _SEED
    _SEED = (_SEED + 1) % 97          # a different grain per drawing
    uid = f"hand{_SEED}"
    inner = f'<g filter="url(#{uid})">{body}</g>' if WOBBLE else body
    return (f'<svg width="{w}" height="{int(w * ratio)}" viewBox="{vb}" '
            f'fill="none" xmlns="http://www.w3.org/2000/svg" stroke="{INK}" '
            f'stroke-width="5" stroke-linecap="round" stroke-linejoin="round">'
            f'{_hand(uid) if WOBBLE else ""}{inner}</svg>')


def get(name: str) -> Doodle:
    try:
        return _REGISTRY[name]
    except KeyError:
        near = [k for k in _REGISTRY if name in k or k in name]
        hint = f" Did you mean: {', '.join(sorted(near))}?" if near else ""
        raise KeyError(f"no doodle named {name!r}.{hint} "
                       f"Run `python render_doodle_sheet.py` to see them all.")


def search(*tags: str) -> list[Doodle]:
    """Every doodle carrying all of these tags."""
    want = set(tags)
    return sorted((d for d in _REGISTRY.values() if want <= set(d.tags)),
                  key=lambda d: d.name)


def for_figure(name: str) -> list[Doodle]:
    """Drawings for a kb/10 register figure. Substring, case-insensitive, so
    "cargo" finds "Cargo cult" and "goodhart" finds "Goodhart's law"."""
    q = name.lower().strip()
    return sorted((d for d in _REGISTRY.values() if d.figure
                   and (q in d.figure.lower() or d.figure.lower() in q)),
                  key=lambda d: d.name)


def figure_index() -> dict[str, str]:
    """Every register figure the catalogue can draw -> the doodle name.

    NOT called `figures`: a module-level function of that name shadows the
    `doodles.figures` submodule, so `from . import figures` binds the function
    and the submodule never loads. Thirty-one drawings went missing that way,
    silently — no ImportError, they simply were not in the registry."""
    return dict(sorted((d.figure, d.name) for d in _REGISTRY.values()
                       if d.figure))


def all_doodles() -> list[Doodle]:
    return sorted(_REGISTRY.values(), key=lambda d: (d.tags[:1], d.name))


def tags() -> dict[str, int]:
    out: dict[str, int] = {}
    for d in _REGISTRY.values():
        for t in d.tags:
            out[t] = out.get(t, 0) + 1
    return dict(sorted(out.items(), key=lambda kv: (-kv[1], kv[0])))


from . import catalogue  # noqa: E402,F401  (populates the registry)
from . import figures  # noqa: E402,F401
from . import machine  # noqa: E402,F401
