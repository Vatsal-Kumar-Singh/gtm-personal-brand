"""Measure what regex-on-output-text actually recovers from a model's citations.

The README for GEO-Consultant claims "100% citation recall vs ~60% from
regex-on-output-text". Neither number was ever measured. This harness measures
the one that *can* be measured.

WHY ONLY ONE OF THEM IS MEASURABLE
----------------------------------
"Which URLs did the model cite?" is answered by `block.annotations[]` — that is
the authoritative list the API returns. So:

  * annotation parsing recall is 1.00 **by definition**, because the annotations
    array is the ground truth. Measuring it against itself is circular, and
    publishing "100%" as an empirical finding would be a category error.
  * regex recall is genuinely open: of the URLs the model really cited, how many
    appear as literal URLs in the prose a regex can see?

So this reports one number — regex recall — plus the structural reason the
annotation path cannot lose anything. That is a smaller claim than the README
makes and a much stronger one, because it is true.

USAGE
-----
    python tools/geo_recall_harness.py --dry-run    # prove the maths, no API, no cost
    python tools/geo_recall_harness.py              # real run, needs OPENAI_API_KEY

Cost: the repo's README puts a keyword at roughly $0.15, so 10 keywords on one
run each is about $1.50. `--runs N` multiplies that. Nothing is called without
OPENAI_API_KEY present.

Output: out/geo-eval/results.json holds every raw response, so the number stays
auditable and a later re-run can be compared against this one.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import statistics
import sys
from dataclasses import asdict, dataclass

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "geo-eval"

# Ten keywords in the domain the tool was built for. Fixed in the file so a
# re-run measures the same thing; changing them invalidates comparison.
KEYWORDS = [
    "best HR software for mid-market companies",
    "employee engagement survey tools comparison",
    "OKR software for startups",
    "performance review software pricing",
    "best 360 feedback tools 2026",
    "HRIS vs HCM what is the difference",
    "employee onboarding software for remote teams",
    "continuous performance management platforms",
    "people analytics tools for HR leaders",
    "best alternatives to Lattice",
]

PROMPT = ("{kw}\n\nAnswer thoroughly and cite your sources.")

# What "most tutorials" do: pull URLs out of the answer text.
RE_BARE = re.compile(r"https?://[^\s<>\)\]\"'}]+")
RE_MARKDOWN = re.compile(r"\[[^\]]*\]\((https?://[^\s\)]+)\)")


def _canon(u: str) -> str:
    """Compare URLs by host+path. Tracking params are not a different source."""
    u = u.strip().rstrip(").,;'\"")
    u = re.sub(r"^https?://", "", u, flags=re.I)
    u = re.sub(r"^www\.", "", u, flags=re.I)
    u = u.split("#")[0].split("?")[0]
    return u.rstrip("/").lower()


def regex_urls(text: str) -> set[str]:
    found = set(RE_MARKDOWN.findall(text)) | set(RE_BARE.findall(text))
    return {_canon(u) for u in found if _canon(u)}


@dataclass
class Result:
    keyword: str
    n_annotations: int
    n_regex_found: int
    n_recovered: int
    recall: float | None
    missed: list[str]

    @property
    def ok(self) -> bool:
        return self.n_annotations > 0


def score(keyword: str, text: str, annotations: list[str]) -> Result:
    truth = {_canon(u) for u in annotations if _canon(u)}
    found = regex_urls(text)
    recovered = truth & found
    return Result(
        keyword=keyword,
        n_annotations=len(truth),
        n_regex_found=len(found),
        n_recovered=len(recovered),
        recall=(len(recovered) / len(truth)) if truth else None,
        missed=sorted(truth - found),
    )


# --- fixtures: prove the measurement is right without spending anything ----

FIXTURES = [
    # the model names a source and pastes the link — regex sees it
    ("inline link",
     "According to [Gartner](https://www.gartner.com/en/hr/insights) the market "
     "grew. See also https://example.com/report for the raw data.",
     ["https://www.gartner.com/en/hr/insights", "https://example.com/report"],
     1.0),
    # the model discusses a source by name only — regex cannot see it
    ("named but not linked",
     "Gartner's 2026 HR technology survey found adoption rising, and SHRM "
     "reported similar numbers in their annual benchmark.",
     ["https://www.gartner.com/en/hr/insights", "https://www.shrm.org/benchmark"],
     0.0),
    # the realistic middle: some linked, some only named
    ("mixed",
     "See [SHRM](https://www.shrm.org/benchmark) for the benchmark. Gartner and "
     "Forrester both reported the same trend.",
     ["https://www.shrm.org/benchmark", "https://www.gartner.com/x",
      "https://www.forrester.com/y"],
     1 / 3),
    # tracking params must not count as a different source
    ("url normalisation",
     "Source: https://www.shrm.org/benchmark?utm_source=chatgpt.com",
     ["https://shrm.org/benchmark/"],
     1.0),
]


def dry_run() -> int:
    print("Fixture check — the measurement logic, with no API calls.\n")
    bad = 0
    for name, text, anns, want in FIXTURES:
        r = score(name, text, anns)
        got = r.recall
        ok = got is not None and abs(got - want) < 1e-9
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {name:<24} recall {got:.2f} "
              f"(want {want:.2f})  missed={len(r.missed)}")
    print(f"\n{len(FIXTURES) - bad}/{len(FIXTURES)} fixtures passed")
    print("\nNote: annotation-parsing recall is not tested because it is 1.00 by")
    print("construction — the annotations array IS the ground truth. A harness")
    print("cannot measure a method against its own output.")
    return 1 if bad else 0


# --- the real run ----------------------------------------------------------

def live(model: str, runs: int) -> int:
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        print("OPENAI_API_KEY is not set. Nothing was called and nothing was "
              "spent.\nSet the key and re-run, or use --dry-run.", file=sys.stderr)
        return 2
    try:
        from openai import OpenAI
    except ImportError:
        print("pip install openai", file=sys.stderr)
        return 2

    client = OpenAI(api_key=key)
    OUT.mkdir(parents=True, exist_ok=True)
    results: list[Result] = []
    raw: list[dict] = []

    for kw in KEYWORDS:
        for run in range(runs):
            resp = client.responses.create(
                model=model,
                tools=[{"type": "web_search_preview"}],
                tool_choice={"type": "web_search_preview"},
                input=PROMPT.format(kw=kw),
            )
            text_parts, anns = [], []
            for item in resp.output:
                if item.type != "message":
                    continue
                for block in item.content:
                    if block.type != "output_text":
                        continue
                    text_parts.append(block.text or "")
                    for a in (block.annotations or []):
                        if a.type == "url_citation":
                            anns.append(a.url)
            text = "\n".join(text_parts)
            r = score(kw, text, anns)
            results.append(r)
            raw.append({"keyword": kw, "run": run, "model": model,
                        "text": text, "annotations": anns,
                        "score": asdict(r)})
            print(f"  {kw[:46]:<46} ann={r.n_annotations:>2} "
                  f"regex={r.n_regex_found:>2} recall="
                  f"{'n/a' if r.recall is None else f'{r.recall:.2f}'}")

    usable = [r for r in results if r.ok]
    (OUT / "results.json").write_text(
        json.dumps({"model": model, "runs": runs, "raw": raw}, indent=2),
        encoding="utf-8")
    return report(usable, model, runs)


def report(usable: list[Result], model: str, runs: int) -> int:
    if not usable:
        print("\nNo response returned any annotations. Nothing measurable.",
              file=sys.stderr)
        return 1
    recalls = [r.recall for r in usable if r.recall is not None]
    total_truth = sum(r.n_annotations for r in usable)
    total_hit = sum(r.n_recovered for r in usable)
    micro = total_hit / total_truth if total_truth else 0.0
    macro = statistics.mean(recalls)

    print(f"\n{'=' * 62}")
    print(f"  model {model} · {len(usable)} responses · {runs} run(s)/keyword")
    print(f"  citations in the annotations array : {total_truth}")
    print(f"  of those, recoverable by regex     : {total_hit}")
    print(f"  REGEX RECALL  micro {micro:.3f}   macro {macro:.3f}")
    if len(recalls) > 1:
        print(f"  spread        min {min(recalls):.2f}  max {max(recalls):.2f}  "
              f"sd {statistics.pstdev(recalls):.3f}")
    print(f"\n  Annotation parsing recovers {total_truth}/{total_truth} by")
    print(f"  construction — the annotations array is the ground truth, so this")
    print(f"  is not an empirical result and must not be published as one.")
    print(f"{'=' * 62}")
    print(f"\n  raw responses: {OUT / 'results.json'}")
    print(f"\n  For the claim register: n={total_truth} citations across "
          f"{len(usable)} responses,\n  {model}, tool_choice=web_search_preview, "
          f"URLs compared on host+path.")
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true",
                    help="check the measurement logic on fixtures; no API, no cost")
    ap.add_argument("--model", default="gpt-4o")
    ap.add_argument("--runs", type=int, default=1,
                    help="runs per keyword (cost multiplier)")
    a = ap.parse_args(argv)
    if a.dry_run:
        return dry_run()
    print(f"About to call the API for {len(KEYWORDS)} keywords x {a.runs} run(s).")
    print(f"The repo's README puts a keyword at roughly $0.15, so expect around "
          f"${0.15 * len(KEYWORDS) * a.runs:.2f}.\n")
    return live(a.model, a.runs)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
