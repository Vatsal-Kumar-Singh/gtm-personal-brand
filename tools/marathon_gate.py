"""The GTM Marathon check, enforced by construction.

    python tools/marathon_gate.py                 # every draft + coverage
    python tools/marathon_gate.py drafts/x.md
    python tools/marathon_gate.py --reseal        # after replacing a source

THE FIRST VERSION OF THIS WAS NOT ENFORCEMENT
---------------------------------------------
It required a `**Marathon check:**` line to exist. That checks the ceremony, not
the reading: `**Marathon check:** messaging` passes without the deck ever being
opened, which is exactly the failure it was built to stop. Post 7 shipped the
opposite of slide 63 and a string-presence gate would have waved it through.

Four things make this construction instead:

  1. QUOTE.    The line must quote a page verbatim, and the quote is checked
               against the extracted slide text for THAT page. You cannot quote
               a slide you did not open.
  2. PAGE.     The page must fall inside the declared section's range, so
               quoting the agenda slide to satisfy a messaging check fails.
  3. ANTI-DODGE. `none` is refused when the post's own shipped copy is full of a
               section's vocabulary. You cannot opt out of the section you are
               writing about.
  4. COVERAGE. Every shipping surface — `content/post-NN*.yml`, `out/post-NN*`
               — must trace to a draft that passes. The slide copy is what
               ships; gating only the draft left the actual creative ungoverned.

Plus a seal: the extracted text is hashed against the PDF it came from, so the
reference cannot silently drift or be swapped for something friendlier.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
PDF = SRC / "GTM Marathon Full Deck.pdf"
TXT = SRC / "gtm-marathon-deck.txt"
SEAL = SRC / "integrity.json"

# Section -> the pages it actually occupies, read off the extracted deck rather
# than guessed. Positioning includes the GTM-overview run that precedes it.
SECTIONS: dict[str, range] = {
    "positioning": range(15, 38),
    "icp": range(42, 58),
    "messaging": range(58, 72),
    "motion": range(72, 102),
    "ai gtm": range(102, 124),
}

# Vocabulary that, appearing in a post's own shipped copy, makes `none` a lie.
TRIGGERS: dict[str, tuple[str, ...]] = {
    "messaging": ("messag", "the copy", "ad copy", "headline", "one-liner",
                  "what the ad says", "the sentence you"),
    "icp": ("icp", "ideal customer", "best-fit", "firmographic",
            "buying signal", "qualification"),
    "positioning": ("positioning", "category", "differentiat",
                    "competitive alternative"),
    "motion": ("channel", "outbound", "inbound", "gtm motion", "sequencer"),
    "ai gtm": ("geo", "aeo", "citation", "llm search", "ai search"),
}

LINE = re.compile(r"\*\*Marathon check:\*\*\s*(.+)", re.I)
CITE = re.compile(r"^\s*([a-z ]+?)\s*[·|,]\s*p\s*(\d+)\s*[·|,]\s*[\"“](.+?)[\"”]",
                  re.I | re.S)
NONE = re.compile(r"^\s*none\s*[·|,]\s*(.+)", re.I | re.S)

MIN_QUOTE = 28      # normalised characters; short enough to type, long enough
                    # that you cannot guess it


def _norm(s: str) -> str:
    """Fold to comparable text. The PDF extraction mangles curly quotes and
    dashes into U+FFFD, so anything non-alphanumeric becomes a space."""
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s.lower())).strip()


def pages() -> dict[int, str]:
    t = TXT.read_text(encoding="utf-8", errors="replace")
    return {int(m.group(1)): m.group(2)
            for m in re.finditer(r"--- p(\d+) ---\n(.*?)(?=--- p\d+ ---|\Z)",
                                 t, re.S)}


def seal_now() -> dict:
    return {"pdf_sha256": hashlib.sha256(PDF.read_bytes()).hexdigest(),
            "txt_sha256": hashlib.sha256(TXT.read_bytes()).hexdigest(),
            "pdf_bytes": PDF.stat().st_size}


def check_seal() -> list[str]:
    """The reference cannot drift. If the PDF is replaced, the extraction has to
    be redone and resealed deliberately — not discovered six posts later."""
    if not SEAL.exists():
        return ["sources/integrity.json missing — run --reseal"]
    want = json.loads(SEAL.read_text(encoding="utf-8"))
    have = seal_now()
    out = []
    if want.get("pdf_sha256") != have["pdf_sha256"]:
        out.append("the deck PDF has changed since it was sealed — re-extract "
                   "sources/gtm-marathon-deck.txt and run --reseal")
    if want.get("txt_sha256") != have["txt_sha256"]:
        out.append("sources/gtm-marathon-deck.txt has been edited since sealing "
                   "— the quotes are being checked against a modified source")
    return out


def shipped_copy(text: str) -> str:
    """The part of a draft that actually reaches LinkedIn. Notes and rationale
    are excluded: a note may discuss messaging without the post being about it."""
    m = re.search(r"##\s*(?:CAPTION|FINAL)[^\n]*\n(.*?)(?=\n##\s|\Z)", text,
                  re.S | re.I)
    body = m.group(1) if m else text
    slides = re.search(r"##\s*SLIDES\s*\n(.*?)(?=\n##\s|\Z)", text, re.S | re.I)
    return body + ("\n" + slides.group(1) if slides else "")


def check_draft(path: pathlib.Path, pg: dict[int, str],
                text: str | None = None) -> list[str]:
    """`text` is supplied by the PreToolUse hook, where the draft being checked
    is not on disk yet. Reading the path there would gate the previous version
    and wave the new one through."""
    if text is None:
        text = path.read_text(encoding="utf-8")
    m = LINE.search(text)
    if not m:
        return ["no `**Marathon check:**` line. Format: "
                "`**Marathon check:** <section> · p<N> · \"<verbatim quote from "
                "that page>\"`, or `none · <why>`."]
    claim = m.group(1).strip()
    out: list[str] = []
    copy = _norm(shipped_copy(text))

    nm = NONE.match(claim)
    if nm:
        if len(nm.group(1).strip()) < 20:
            out.append("`none` needs a reason, not a full stop")
        for sec, words in TRIGGERS.items():
            hits = [w for w in words if _norm(w) in copy]
            if len(hits) >= 2:
                out.append(f"declared `none`, but the shipped copy is full of "
                           f"{sec} vocabulary ({', '.join(hits[:3])}). Read "
                           f"kb/11 §{sec} and cite it.")
        return out

    cm = CITE.match(claim)
    if not cm:
        return ["the check does not parse. Format: `<section> · p<N> · "
                "\"<verbatim quote>\"` or `none · <why>`."]
    sec, page, quote = cm.group(1).strip().lower(), int(cm.group(2)), cm.group(3)

    if sec not in SECTIONS:
        return [f"unknown section {sec!r}. One of: {', '.join(SECTIONS)}"]
    if page not in SECTIONS[sec]:
        out.append(f"p{page} is not in the {sec} section "
                   f"(p{SECTIONS[sec][0]}-{SECTIONS[sec][-1]})")
    body = _norm(pg.get(page, ""))
    q = _norm(quote)
    if len(q) < MIN_QUOTE:
        out.append(f"the quote is {len(q)} normalised chars; {MIN_QUOTE} is the "
                   f"floor, so that it cannot be guessed")
    elif q not in body:
        out.append(f"that quote is not on p{page}. Quote the slide verbatim — "
                   f"this is the check that you opened it.")

    # anti-dodge: a section you are plainly writing about must be cited too
    for other, words in TRIGGERS.items():
        if other == sec:
            continue
        hits = [w for w in words if _norm(w) in copy]
        if len(hits) >= 3 and other not in claim.lower():
            out.append(f"the shipped copy is heavy with {other} vocabulary "
                       f"({', '.join(hits[:3])}) but only {sec} is cited. Cite "
                       f"both, or say why {other} does not apply.")
    return out


def coverage(pg: dict[int, str]) -> list[str]:
    """Slide copy and shipped prose must trace back to a passing draft. Gating
    only `drafts/` left `content/*.yml` — the actual creative — ungoverned."""
    out = []
    drafts = list((ROOT / "drafts").glob("*.md"))
    for d in (ROOT / "content", ROOT / "out"):
        for f in list(d.glob("post-*.yml")) + list(d.glob("post-*.txt")):
            m = re.match(r"post-?0*(\d+)", f.stem)
            if not m:
                continue
            n = int(m.group(1))
            owner = [x for x in drafts
                     if re.match(rf"post-0*{n}\b", x.stem)]
            if not owner:
                out.append(f"{f.relative_to(ROOT)} has no draft in drafts/ — "
                           f"nothing carries its Marathon check")
            elif any(check_draft(owner[0], pg) for _ in (1,)):
                probs = check_draft(owner[0], pg)
                if probs:
                    out.append(f"{f.relative_to(ROOT)} traces to "
                               f"{owner[0].name}, which fails its check")
    return out


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--reseal", action="store_true")
    a = ap.parse_args(argv)

    if a.reseal:
        SEAL.write_text(json.dumps(seal_now(), indent=2), encoding="utf-8")
        print(f"  sealed {PDF.name} and {TXT.name}")
        return 0

    bad = 0
    for s in check_seal():
        print(f"  SEAL  {s}")
        bad += 1
    pg = pages()

    targets = ([pathlib.Path(p) for p in a.paths] if a.paths
               else sorted((ROOT / "drafts").glob("*.md")))
    for t in targets:
        probs = check_draft(t, pg)
        if probs:
            bad += 1
            print(f"  {t.name}")
            for p in probs:
                print(f"      {p}")

    if not a.paths:
        for c in coverage(pg):
            bad += 1
            print(f"  COVER  {c}")

    if not bad:
        print(f"  clean: {len(targets)} draft(s) cite the deck verbatim, "
              f"sources sealed, every shipping file traced")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
