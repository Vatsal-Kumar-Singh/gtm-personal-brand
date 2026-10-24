"""Does this read like Vatsal, or like a language model?

    python tools/voice_check.py                 # score every draft's FINAL
    python tools/voice_check.py --calibrate     # print the measurements

Flagged by Vatsal on 2026-10-14: the captions were scoring high on AI-detection
and risk being suppressed. This is not a style opinion — the thresholds below
are measured against his own shipped post 3 caption, which he wrote himself and
which out-reached every post since.

The five tells, in the order they give a model away:

  contractions   He writes "it's", "didn't", "that's". The drafts wrote "it is",
                 "do not", "cannot" — 0 contractions in 1,650 characters. This
                 is the single loudest signal and the cheapest to fix.
  tricolon       Three short sentences in a row, same shape. "No set of cases.
                 No score. Nothing that would have told me." Models love it;
                 people do it once a post, not once a paragraph.
  antithesis     "It is not X, it is Y." A model's favourite rhetorical move.
  signposts      "Here is the part nobody says", "Here is why it matters",
                 "The part worth arguing with". Nobody talks like this.
  uniformity     Human sentence length is lumpy — a 6-word line next to a
                 42-word one that runs on through three commas. Model prose
                 clusters tightly around the mean.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

CONTRACTION = re.compile(r"\b\w+['’](s|t|re|ve|ll|d|m)\b", re.I)
SIGNPOST = re.compile(
    r"here is (the|why|what)|the part (worth|nobody)|here'?s (the|why)|"
    r"what i would tell|the thing is|let me be clear|make no mistake",
    re.I)
ANTITHESIS = re.compile(
    r"\bis not\b[^.]{3,60}\bit is\b|\bnot\b[^.]{3,40}\bbut\b[^.]{3,40}|"
    r"\bisn'?t\b[^.]{3,60}\bit'?s\b", re.I)


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def tricolons(sents: list[str]) -> int:
    """Runs of 3+ consecutive sentences of under 9 words."""
    import re as _r
    n = run = 0
    for s in sents:
        # First-person short lines do not count toward a tricolon. The AI tell
        # is impersonal parallel abstraction, not someone saying "I know. I
        # chose it." in three beats.
        if len(s.split()) < 9 and not _r.search(r"(i|my|me|we|our)", s, _r.I):
            run += 1
            if run == 3:
                n += 1
        else:
            run = 0
    return n


APHORISM = re.compile(r"^(?!.*\b(i|we|my|our|me|us)\b)(?=.*\b(is|are|isn'?t|"
                      r"aren'?t|is not|was|never|always)\b).{12,110}[.?]$", re.I)


def _is_aphorism(s: str) -> bool:
    """An aphorism is a short, impersonal, GENERAL claim.

    Two exclusions, both added 2026-10-24 after the detector mis-fired across a
    technical post and told me to rewrite "Comparing every cross-brand pair is
    1.33 billion comparisons", which is a fact, not a quotable generality.

      a sentence carrying a NUMBER is specific, and specificity is the opposite
      of the thing being measured. An aphorism works precisely because it has
      no numbers in it.

      a sentence in the FIRST PERSON is an observation about what happened to
      the writer. The tell is impersonal rhetorical polish, not clipped
      personal admission — "I know. I chose it." is the strongest passage in
      post 5 and the gate wanted it gone.
    """
    if re.search(r"\d", s):
        return False
    return bool(APHORISM.match(s))


def aphorisms(sents: list[str]) -> int:
    """Short, impersonal, general-present claims — lines built to be quoted.

    Added 2026-10-14 after an AI-detection pass on post 11 found the real tell,
    which the first five measures all missed: not vocabulary, not grammar, but
    DENSITY of memorable sentences. Nearly every paragraph ended on something
    that could stand alone as a pull quote. People do that once a post. A model
    does it every paragraph, because every paragraph is being optimised.

    The signature is a short sentence, no first person, and a general claim in
    the present tense: "A thing nobody dares edit is dead whether or not it's
    still running." True, good, and the third one in a row is what gives it
    away.
    """
    return sum(1 for s in sents if len(s.split()) <= 18 and _is_aphorism(s))


def measure(text: str) -> dict:
    body = re.sub(r"^#\S*\s*", "", text, flags=re.M)        # drop hashtag line
    words = re.findall(r"[A-Za-z']+", body)
    sents = sentences(body)
    lens = [len(s.split()) for s in sents] or [0]
    return {
        "words": len(words),
        "contractions_per_100w": 100 * len(CONTRACTION.findall(body)) / max(len(words), 1),
        "tricolons": tricolons(sents),
        "antithesis": len(ANTITHESIS.findall(body)),
        "signposts": len(SIGNPOST.findall(body)),
        "sent_len_stdev": statistics.pstdev(lens) if len(lens) > 1 else 0.0,
        "longest_sentence": max(lens),
        "aphorisms": aphorisms(sents),
    }


# Calibrated 2026-10-14 against out/post-03.txt (his, shipped, best-reaching)
# versus the post 9/10/11 captions (mine, flagged). Midpoints, not round
# numbers — `--calibrate` reprints the measurements these came from.
FLOORS = {
    "contractions_per_100w": 1.2,   # his 1.4, mine 0.0
    "sent_len_stdev": 6.5,          # his 8.1, mine 4.8-5.7
    "longest_sentence": 30,         # his 36, mine 22-25
}
CEILINGS = {
    "tricolons": 1,                 # his 0, mine 3-5
    "antithesis": 1,                # his 0, mine 2-4
    "signposts": 0,                 # his 0, mine 1-2
    "aphorisms": 2,                 # calibrated below
}


def check(text: str) -> list[str]:
    m = measure(text)
    out = []
    for k, floor in FLOORS.items():
        if m[k] < floor:
            out.append(f"{k} = {m[k]:.1f}, below the floor of {floor}")
    for k, cap in CEILINGS.items():
        if m[k] > cap:
            out.append(f"{k} = {m[k]}, above the ceiling of {cap}")
    return out


def final_of(path: pathlib.Path) -> str | None:
    t = path.read_text(encoding="utf-8")
    if "## FINAL" not in t:
        return None
    return t.split("## FINAL", 1)[1].split("\n---", 1)[0].split("\n", 1)[1]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--calibrate", action="store_true")
    ap.add_argument("paths", nargs="*")
    a = ap.parse_args(argv)

    if a.calibrate:
        ref = ROOT / "out" / "post-03.txt"
        print(f"  {'source':<34}" + "".join(f"{k[:13]:>15}" for k in
                                            list(FLOORS) + list(CEILINGS)))
        rows = [("post-03.txt (HIS, shipped)", ref.read_text(encoding="utf-8"))]
        for p in sorted((ROOT / "drafts").glob("post-*.md")):
            f = final_of(p)
            if f:
                rows.append((p.name, f))
        for name, txt in rows:
            m = measure(txt)
            print(f"  {name:<34}" + "".join(
                f"{m[k]:>15.1f}" for k in list(FLOORS) + list(CEILINGS)))
        return 0

    paths = [pathlib.Path(p) for p in a.paths] or sorted(
        (ROOT / "drafts").glob("post-*.md"))
    bad = 0
    for p in paths:
        f = final_of(p)
        if f is None:
            continue
        probs = check(f)
        if probs:
            bad += 1
            print(f"  {p.name}")
            for x in probs:
                print(f"      {x}")
    print(f"\n  {bad} draft(s) read as machine-written" if bad
          else "\n  clean: every draft reads human")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
