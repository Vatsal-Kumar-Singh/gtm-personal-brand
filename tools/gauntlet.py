"""The gauntlet, for the personal account.

Generate -> validate deterministically -> judge independently -> revise, the same
loop as `linkedin-content-engine/.claude/skills/content-gauntlet`. The point is
that no draft reaches LinkedIn without something having tried to reject it first.

    python tools/gauntlet.py out/post-04.txt
    python tools/gauntlet.py out/post-04.txt --calibrate   # record, do not enforce
    python tools/gauntlet.py --rank post-04                # ship the best iteration
    python tools/gauntlet.py --audit                       # which criteria ever fire

Differences from the client engine, deliberate:

  * Generation is not automated here. A human (or this session) writes the draft;
    the gauntlet grades it and hands back a revision packet. The loop is
    run -> revise -> run, with every iteration stored.
  * The judge runs through the `claude` CLI on the Max subscription, so no
    external API key is involved.

JUDGE INDEPENDENCE, LABELLED HONESTLY
-------------------------------------
The skill's rule: a model favours phrasing that sounds like itself, so say what
you actually have. This stamps every run:

  INDEPENDENT  different model family from whatever wrote the draft
  PARTIAL      same family, different model  (e.g. drafted by Opus, judged by Haiku)
  DEGRADED     the same model judging its own voice

Without an external key, INDEPENDENT is not reachable. Judging with a different
Claude model gets PARTIAL, which is the honest ceiling here, and the default.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field, asdict
from datetime import datetime, date

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lint_draft as L  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "out" / "gauntlet"


# --- structural gates ------------------------------------------------------
# The skill's first rule: put a rule in the gates whenever it CAN go there, a
# gate that fires being worth more than a judge that might. Three criteria used
# to live in the rubric — first-line length, blank-line separation, and the
# promise of a future post — and all three have a right answer. Asking a model
# to count words is paying for judgement and getting arithmetic.

FORWARD_POINTER = re.compile(
    r"(?i)\b(?:next|following|tomorrow'?s|my next)\s+post\b"
    r"|\bmore on (?:this|that) (?:next|soon|tomorrow)\b"
    r"|\bpart (?:two|2) (?:coming|next|tomorrow)\b")


def structural(text: str) -> list[dict]:
    """Deterministic shape checks, returned in the same shape as lint findings."""
    out: list[dict] = []
    body = [ln for ln in text.strip().splitlines()]
    first = next((ln for ln in body if ln.strip()), "")

    def add(rule, line, excerpt, message, severity="error"):
        out.append({"rule": rule, "line": line, "excerpt": excerpt[:74],
                    "message": message, "severity": severity})

    words = len(first.split())
    if words > 10:
        add("hook-length", 1, first,
            f"kb/08: the first line is what shows before 'see more'. This one is "
            f"{words} words; the ceiling is 10.")

    m = FORWARD_POINTER.search(text)
    if m:
        ln = text[:m.start()].count("\n") + 1
        add("forward-pointer", ln, m.group(0),
            "A promise of a future post is a debt the calendar may not pay. "
            "Post 4's was cut at the last minute and post 5 then had to stand "
            "on its own. Say the thing or do not raise it.")

    # A wall of text loses the scroll. Blocks are separated by a blank line;
    # a block over ~320 chars is a wall regardless of how good it is.
    blocks, cur = [], []
    for ln in body:
        if ln.strip():
            cur.append(ln)
        elif cur:
            blocks.append(" ".join(cur)); cur = []
    if cur:
        blocks.append(" ".join(cur))
    for i, b in enumerate(blocks):
        if len(b) > 320:
            ln = text.find(b[:40])
            add("wall-of-text", text[:max(ln, 0)].count("\n") + 1, b,
                f"block {i + 1} runs {len(b)} characters with no break; "
                f"kb/08 wants one idea per block", severity="warn")
    return out


# --- the rubric ------------------------------------------------------------
# Rules this rubric follows, and why (see the content-gauntlet skill, "Writing
# a criterion"):
#
#   * Binary. A 1-5 scale collapses to 3 and tells you nothing.
#   * One failure mode each, not a quality. "Is the hook good" is unanswerable;
#     "does line one state the claim or only name the topic" is answerable.
#   * Decidable from the draft alone. A criterion needing facts the judge does
#     not have gets guessed at, and a guess scores the same as a judgement.
#   * Not already a gate. Duplicating a regex wastes the judge and anchors it.
#   * Carries a `fails_when`. A criterion without a concrete failure example is
#     read differently by every model and by the same model twice.
#
# Most of these exist because something actually went wrong on this account.

@dataclass(frozen=True)
class Criterion:
    id: str
    ask: str
    fails_when: str


RUBRIC: list[Criterion] = [
    # --- hook -------------------------------------------------------------
    Criterion("H1",
              "Line one states the claim itself, not the topic of the claim.",
              "'Here is what I learned about deduplicating franchise data' "
              "names the subject and withholds the claim."),
    Criterion("H2",
              "The hook turns on a lever — a number, a concession, a cost, a "
              "named mistake, a refusal — rather than a formula.",
              "'Most people get this wrong. Here is why.' is a formula with no "
              "lever in it."),

    # --- argument ---------------------------------------------------------
    Criterion("A1",
              "The post is one archetype, not two stapled together.",
              "A build teardown that finishes with three paragraphs of general "
              "industry commentary."),
    Criterion("A2",
              "Every paragraph is load-bearing: delete any one and the argument "
              "is worse.",
              "A paragraph restating the previous one in different words, or "
              "added to reach a character floor."),
    Criterion("A3",
              "The post argues from something the author did or measured, not "
              "from something the author read.",
              "'Studies show buyers are most of the way through the journey "
              "before contacting sales.'"),

    # --- evidence ---------------------------------------------------------
    Criterion("E1",
              "Every number carries its qualifier in the post, not by "
              "implication.",
              "'We got 2,199 ICP accounts' with no mention that 11,878 were "
              "excluded to get there."),
    Criterion("E2",
              "Where a funnel or a chain of steps is described, the rate quoted "
              "is end to end, not the best single stage.",
              "Quoting a 67% entity-match rate when 41% survived to the end. "
              "This happened on post 4 and had to be corrected."),
    Criterion("E3",
              "The caveat would change a reader's decision if they believed it.",
              "'Of course, your mileage may vary' costs the author nothing and "
              "tells the reader nothing."),
    Criterion("E4",
              "Anything presented as a measurement could actually have been "
              "measured; an argument is labelled as an argument.",
              "Claiming ~100% recall against a ground truth that IS the thing "
              "being measured — unmeasurable in principle, not merely "
              "unmeasured."),

    # --- structure --------------------------------------------------------
    Criterion("S1",
              "The closing ask is a task or a question a peer would actually "
              "answer, not an invitation to agree.",
              "'Thoughts?' and 'Agree?' are requests for a reaction, not a "
              "reply."),

    # --- voice ------------------------------------------------------------
    Criterion("V1",
              "It reads as a person typing: contractions, some loose sentences, "
              "no stacked em-dashes, no three-item rule of three in every "
              "paragraph.",
              "Every sentence the same length, every list exactly three items."),
    Criterion("V2",
              "No sentence would sound odd said aloud to a colleague.",
              "'This unlocks step-change efficiency across the motion.'"),
    Criterion("V3",
              "Any term a competent marketer outside GTM tooling could not "
              "infer is either glossed in the sentence or cut.",
              "Using 'status quo', 'ICP' and 'firmographics' in one post with "
              "none of them explained."),

    # --- figure -----------------------------------------------------------
    Criterion("F1",
              "At most one figure, and it means exactly what the post needs it "
              "to mean.",
              "Reaching for survivorship bias and then using it to mean 'small "
              "sample size'."),

    # --- wedge ------------------------------------------------------------
    Criterion("W1",
              "Could a competent GTM engineer with no measurement discipline "
              "have written this exact post? If yes, it is off-wedge.",
              "Anything that would survive unchanged if every number in it were "
              "replaced with a different number."),
]

JUDGE_PROMPT = """You are grading one LinkedIn post for a GTM engineer's personal account.

The account's position: mechanism over tooling, and success that reproduces \
across verticals. Its differentiator is that the caveat next to a number is the \
content, not a liability.

Grade the draft against each criterion INDEPENDENTLY. Each is binary. A criterion \
you are unsure about is a fail — say so in `problem` rather than passing it to be \
safe.

Each criterion carries `fails_when`: a concrete example of the failure it is \
looking for. Use it to calibrate. It is an example, not the only way to fail.

For each criterion return pass true/false, and when false a `problem` (what is \
wrong in THIS draft, quoting the offending words) and a `fix` (replacement \
wording, not advice).

Return ONLY JSON, no prose around it:
{{"criteria": [{{"id": "H1", "pass": true, "problem": "", "fix": ""}}, ...]}}

CRITERIA
{rubric}

DRAFT
---
{draft}
---
"""


@dataclass
class Iteration:
    n: int
    stamp: str
    source: str
    text: str
    gate_errors: list[dict] = field(default_factory=list)
    gate_warnings: list[dict] = field(default_factory=list)
    judge: dict = field(default_factory=dict)
    independence: str = "UNJUDGED"

    @property
    def clean(self) -> bool:
        return not self.gate_errors

    @property
    def judged_pass(self) -> int:
        return sum(1 for c in self.judge.get("criteria", []) if c.get("pass"))

    @property
    def judged_total(self) -> int:
        return len(self.judge.get("criteria", []))


def gates(text: str) -> tuple[list[dict], list[dict]]:
    rules, register = L._load()
    problems = L.selfcheck(rules, register)
    if problems:
        raise SystemExit("selfcheck failed; fix rules/register first:\n  "
                         + "\n  ".join(problems))
    findings = [asdict(f) for f in L.lint(text, rules, register, date.today())]
    findings += structural(text)
    err = [f for f in findings if f["severity"] == "error"]
    warn = [f for f in findings if f["severity"] != "error"]
    return err, warn


def _independence(judge_model: str, drafted_by: str) -> str:
    if not judge_model or not drafted_by:
        return "DEGRADED"
    if judge_model.split("-")[0].lower() == drafted_by.split("-")[0].lower():
        return "DEGRADED"
    return "PARTIAL"   # INDEPENDENT needs a non-Claude family; not reachable here


def run_judge(prompt: str, model: str, drafted_by: str,
              rubric=None) -> tuple[dict, str]:
    """Run one judging prompt through the CLI and parse what comes back.

    Shared with `design_gauntlet`, which carried a verbatim copy of the
    subprocess call, the auth-failure detection and the JSON extraction. Two
    copies of "tell a failed login from an answer" is one copy too many."""
    cmd = ["claude", "-p", prompt]
    if model:
        cmd[1:1] = ["--model", model]
    try:
        r = subprocess.run(cmd, capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=300)
    except FileNotFoundError:
        return {"error": "claude CLI not found"}, "UNJUDGED"
    except subprocess.TimeoutExpired:
        return {"error": "judge timed out"}, "UNJUDGED"
    blob = ((r.stdout or "") + "\n" + (r.stderr or "")).strip()
    # The CLI reports an expired login on stdout and can still exit 0, so the
    # return code alone is not enough to tell a failure from an answer.
    if re.search(r"failed to authenticate|oauth session expired|/login",
                 blob, re.I):
        return {"error": "the claude CLI login has expired — run `claude` and "
                         "sign in, then re-run. No draft was judged."}, "UNJUDGED"
    if r.returncode != 0:
        return {"error": f"claude CLI exited {r.returncode}: "
                         f"{blob[:280] or '(no output)'}"}, "UNJUDGED"
    m = re.search(r"\{.*\}", r.stdout or "", re.S)
    if not m:
        return {"error": "judge returned no JSON",
                "raw": blob[:300]}, "UNJUDGED"
    try:
        parsed = json.loads(m.group(0))
    except json.JSONDecodeError as e:
        return {"error": f"bad JSON: {e}", "raw": r.stdout[:300]}, "UNJUDGED"
    # A judge that silently drops criteria looks like a better score. Say so.
    seen = {c.get("id") for c in parsed.get("criteria", [])}
    missing = [c.id for c in (rubric or RUBRIC) if c.id not in seen]
    if missing:
        parsed["unscored"] = missing
    return parsed, _independence(model, drafted_by)


def judge(text: str, model: str, drafted_by: str) -> tuple[dict, str]:
    """Grade the draft in a fresh CLI session. It sees the draft and the rubric
    and nothing else — no generator reasoning, no gate findings. Anchoring the
    judge on what the validator already found destroys the second opinion."""
    rubric = "\n\n".join(f"{c.id}: {c.ask}\n    fails_when: {c.fails_when}"
                         for c in RUBRIC)
    return run_judge(JUDGE_PROMPT.format(rubric=rubric, draft=text),
                     model, drafted_by)


def packet(it: Iteration) -> str:
    """The revision packet: problems and replacement wording. No scores —
    hand a generator a number and it argues with the number instead of fixing
    the text. Passing criteria are listed by id so a fix does not break them."""
    out = [f"REVISION PACKET — {it.source}, iteration {it.n}", ""]

    if it.gate_errors:
        out.append("GATES — these block the post. Not negotiable.")
        for f in it.gate_errors:
            out.append(f"  [{f['rule']}] line {f['line']}")
            out.append(f"      {f['excerpt']}")
            out.append(f"      {f['message']}")
        out.append("")

    failed = [c for c in it.judge.get("criteria", []) if not c.get("pass")]
    if failed:
        out.append(f"JUDGE ({it.independence}) — problems and replacement wording.")
        for c in failed:
            out.append(f"  [{c['id']}] {c.get('problem', '').strip()}")
            if c.get("fix"):
                out.append(f"      -> {c['fix'].strip()}")
        out.append("")

    passed = [c["id"] for c in it.judge.get("criteria", []) if c.get("pass")]
    if passed:
        out.append("ALREADY PASSING — do not break these while fixing the above:")
        out.append("  " + " · ".join(passed))
        out.append("")

    if it.judge.get("unscored"):
        out.append("NOT SCORED — the judge skipped these, so they are unknown, "
                   "not passing:")
        out.append("  " + " · ".join(it.judge["unscored"]))
        out.append("")

    if it.gate_warnings:
        out.append("WARNINGS — look, do not necessarily act:")
        for f in it.gate_warnings:
            out.append(f"  [{f['rule']}] line {f['line']}: {f['message'][:110]}")
    return "\n".join(out)


def store(it: Iteration, slug: str) -> pathlib.Path:
    d = OUT / slug
    d.mkdir(parents=True, exist_ok=True)
    p = d / f"iter-{it.n:02d}.json"
    p.write_text(json.dumps(asdict(it), indent=2), encoding="utf-8")
    return p


def load_all(slug: str) -> list[Iteration]:
    d = OUT / slug
    if not d.exists():
        return []
    out = []
    for p in sorted(d.glob("iter-*.json")):
        out.append(Iteration(**json.loads(p.read_text(encoding="utf-8"))))
    return out


def rank(its: list[Iteration]) -> list[Iteration]:
    """Iteration is not monotonic — a fourth attempt can be worse than the
    third. A draft that trips a gate never wins, however well the judge liked
    it."""
    # On a tie, prefer the later iteration: it is the more revised one. The
    # first version of this sorted by -n and so shipped the oldest draft.
    return sorted(its, key=lambda i: (i.clean, i.judged_pass, i.n), reverse=True)


def audit() -> str:
    """Which criteria have ever fired. A criterion that never fails across a
    real body of work is either genuinely satisfied or dead weight, and the two
    look identical from inside a single run. This is the only way to tell."""
    fired: Counter = Counter()
    scored: Counter = Counter()
    runs = 0
    for d in sorted(OUT.glob("*")):
        for it in load_all(d.name):
            cs = it.judge.get("criteria", [])
            if not cs:
                continue
            runs += 1
            for c in cs:
                scored[c["id"]] += 1
                if not c.get("pass"):
                    fired[c["id"]] += 1
    if not runs:
        return ("No judged iterations stored yet, so no criterion has had a "
                "chance to fire. Run the gauntlet with a working judge first.")
    out = [f"RUBRIC AUDIT — {runs} judged iteration(s)", ""]
    for c in RUBRIC:
        n, s = fired[c.id], scored[c.id]
        mark = "never fired" if not n else f"{n}/{s} failed"
        flag = "  <- dead weight?" if s >= 5 and n == 0 else ""
        out.append(f"  {c.id:<4} {mark:<16}{flag}")
        if s == 0:
            out[-1] = f"  {c.id:<4} never scored     <- judge is dropping it"
    out.append("")
    out.append("A criterion scored 5+ times and never failed is doing no work. "
               "Either sharpen it until it can fail, or delete it.")
    return "\n".join(out)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("draft", nargs="?", help="path to the draft to grade")
    ap.add_argument("--rank", metavar="SLUG",
                    help="rank stored iterations and name the one to ship")
    ap.add_argument("--audit", action="store_true",
                    help="report which rubric criteria ever fire")
    ap.add_argument("--calibrate", action="store_true",
                    help="record findings, do not fail the run")
    ap.add_argument("--judge-model", default="haiku",
                    help="'' to skip the judge; a different model to the one "
                         "that drafted gets PARTIAL rather than DEGRADED")
    ap.add_argument("--drafted-by", default="opus")
    a = ap.parse_args(argv)

    if a.audit:
        print(audit())
        return 0

    if a.rank:
        its = load_all(a.rank)
        if not its:
            print(f"no iterations stored for {a.rank!r}", file=sys.stderr)
            return 1
        ordered = rank(its)
        print(f"{len(its)} iteration(s) for {a.rank}\n")
        for i in ordered:
            flag = "clean" if i.clean else f"{len(i.gate_errors)} gate error(s)"
            score = (f"{i.judged_pass}/{i.judged_total}" if i.judged_total
                     else "unjudged")
            print(f"  iter {i.n:02d}  {flag:<18} judge {score:<8} "
                  f"{i.independence}")
        best = ordered[0]
        print(f"\n  ship iteration {best.n:02d}"
              + ("" if best.clean else "  — but it still trips a gate; nothing "
                                       "here is shippable"))
        return 0 if best.clean else 1

    if not a.draft:
        ap.print_help()
        return 1
    src = pathlib.Path(a.draft)
    if not src.is_absolute():
        src = ROOT / a.draft
    if not src.exists():
        print(f"no such draft: {a.draft}", file=sys.stderr)
        return 1

    raw = src.read_text(encoding="utf-8")
    text = L.copy_of(str(src), raw)
    # The slug carries the directory: out/post-04.txt is the post copy and
    # content/post-04.yml is the slide copy, and they are different artefacts.
    # Keying on the stem alone put both in one history and ranked across them.
    rel = src.relative_to(ROOT)
    slug = f"{rel.parent.name}-{src.stem}"
    n = len(load_all(slug)) + 1

    err, warn = gates(text)
    jr, indep = ({}, "UNJUDGED")
    if a.judge_model != "":
        print(f"  judging with {a.judge_model} …")
        jr, indep = judge(text, a.judge_model, a.drafted_by)

    it = Iteration(n=n, stamp=datetime.now().isoformat(timespec="seconds"),
                   source=str(src.relative_to(ROOT)), text=text,
                   gate_errors=err, gate_warnings=warn, judge=jr,
                   independence=indep)
    p = store(it, slug)

    print()
    print(packet(it))
    # `in`, not `.get()` — an empty error string is falsy and used to print
    # nothing at all, which is how a failed judge looked like a clean pass.
    if "error" in jr:
        print(f"\n  JUDGE DID NOT RUN: {jr['error'] or '(no detail)'}")
        print("  Gates still applied. Treat this run as gates-only.")
    print(f"\n  stored {p.relative_to(ROOT)}")

    if a.calibrate:
        print("\n  CALIBRATION — findings recorded, run not failed. Hand-score a "
              "sample\n  against these before enforcing any threshold.")
        return 0
    if err:
        print(f"\n  {len(err)} gate error(s). Not shippable.")
        return 1
    print(f"\n  gates clean"
          + (f", judge {it.judged_pass}/{it.judged_total} ({indep})"
             if it.judged_total else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
