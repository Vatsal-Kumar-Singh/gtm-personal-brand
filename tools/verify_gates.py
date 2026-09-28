"""Break every gate on purpose and confirm it notices.

    python tools/verify_gates.py

`content-gauntlet` §"A green suite proves nothing on its own": a passing lint is
not evidence the gates work. It is equally consistent with gates that never fire.
So each one gets a string that must trip it and a string that must not, and the
suite fails if either result is wrong.

It also checks the failure mode that skill names first — **a gate satisfied by
another gate** — by asserting each case is caught by the rule it is aimed at,
not merely by something else that happened to fire.

Nothing here writes to the repo. The drift test doctors the register in memory.
"""
from __future__ import annotations

import pathlib
import re
import sys
import yaml
from dataclasses import dataclass
from datetime import date

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import lint_draft as L  # noqa: E402

TODAY = date(2026, 9, 20)


@dataclass
class Case:
    gate: str            # substring of the rule name that must fire
    why: str
    trips: str           # must produce an error from `gate`
    passes: str          # must produce no error at all


CASES = [
    Case("Part IV — Edison",
         "a myth asserted in its popular form",
         "Edison invented the light bulb and changed everything.",
         "Edison did not invent the bulb. Twenty lamps preceded him; he made it "
         "distributable."),
    Case("Part IV — Newton",
         "a myth the hedge must rescue",
         "An apple fell on Newton's head and gravity arrived.",
         "The story goes that an apple fell on Newton's head. It did not."),
    Case("Part IV — The Hawthorne effect",
         "a contested effect stated as fact",
         "The Hawthorne effect proves people work harder when watched.",
         "The Hawthorne effect is contested: Levitt and List found little in the "
         "original data."),
    Case("Part VI — banned filler",
         "banned filler, including inflections",
         "It really moved the needle for us.",
         "It changed the reply rate."),
    Case("Part V — slang (dead",
         "a dead slang term",
         "The pipeline was absolutely bussin last quarter.",
         "The pipeline was strong last quarter."),
    Case("Part V — slang (wrong register",
         "slang that is current but wrong for this account",
         "No cap, the list was the problem.",
         "Honestly, the list was the problem."),
    # Both strings must be multi-line: in a one-liner the whole post is line
    # one, so the headline rule fires and masks the rule under test. That is
    # the "gate satisfied by another gate" failure, seen from the test side.
    Case("Part V — more than one slang",
         "more than one slang term in a post",
         "The list was the problem.\n\nOur ICP was delulu and the tooling was mid.",
         "The list was the problem.\n\nOur ICP was delulu and the tooling was fine."),
    Case("Part V — slang in the headline",
         "slang in line one",
         "Our ICP was delulu.\n\nAnd the list never recovered.",
         "Our ICP was built from reasoning.\n\nIt was delulu, in hindsight."),
    Case("Part VI — re-cut window",
         "a figure already shipped, inside the window",
         "Even a broken clock is right twice a day.",
         "Even a stopped watch tells you something."),
    Case("unregistered number",
         "a number absent from the claim register",
         "We hit a 7.4% reply rate.",
         "We hit a 2.3% reply rate."),
]


def _errors(text: str) -> list[L.Finding]:
    rules, register = L._load()
    return [f for f in L.lint(text, rules, register, TODAY)
            if f.severity == "error"]


def run_cases() -> int:
    bad = 0
    print("Gate verification — each gate broken on purpose.\n")
    for c in CASES:
        trips = _errors(c.trips)
        passes = _errors(c.passes)

        fired = [f for f in trips if c.gate in f.rule]
        other = [f for f in trips if c.gate not in f.rule]

        ok_trip = bool(fired)
        ok_pass = not passes
        # the failure mode: a case "caught" only by a different gate proves
        # nothing about the gate it was written for
        only_other = not fired and bool(other)

        status = "PASS" if (ok_trip and ok_pass) else "FAIL"
        bad += status == "FAIL"
        print(f"  {status}  {c.why}")
        if not ok_trip:
            print(f"        did NOT fire: {c.gate}")
            if only_other:
                print(f"        (only caught by: "
                      f"{', '.join(sorted({f.rule for f in other}))})")
        if not ok_pass:
            print(f"        clean version wrongly flagged: "
                  f"{[f.rule for f in passes]}")
    return bad


def run_drift() -> int:
    """The selfcheck is a gate too. Break the register and confirm it notices."""
    print("\nSelfcheck — the rules/register tie.\n")
    rules, register = L._load()
    bad = 0

    clean = L.selfcheck(rules, register)
    ok = not clean
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  the repo as it stands is consistent")
    if not ok:
        for p in clean:
            print(f"        {p}")

    # add a Part IV figure with no rule behind it
    doctored = register.replace(
        "| **The boiling frog** |",
        "| **The Ford quote about faster horses** | Ford said it | He did not |\n"
        "| **The boiling frog** |", 1)
    found = L.selfcheck(rules, doctored)
    ok = any("no rule" in p for p in found)
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  a new Part IV figure with no rule is "
          f"caught")

    # remove a banned phrase's rule and confirm the register notices
    stripped = {**rules, "banned": {**rules["banned"],
                                    "phrases": [p for p in rules["banned"]["phrases"]
                                                if "secret sauce" not in p]}}
    found = L.selfcheck(stripped, register)
    ok = any("secret sauce" in p for p in found)
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  a banned phrase losing its rule is "
          f"caught")
    return bad


def run_series() -> int:
    """The shelf gate.

    The mutations are derived from the file, never hardcoded. The first version
    pasted literal hex values in; when the palette was re-solved those strings
    stopped matching, the `replace` became a no-op, the doctored file was
    identical to the real one and all three tests silently went green-to-red
    for the wrong reason. A test that names the data it mutates rots with it.

    Written on disk inside try/finally, because an earlier run died on a console
    encoding mid-test and left content/series.yml broken."""
    import design_gates as D
    bad = 0
    src = D.ROOT / "content" / "series.yml"
    real = src.read_text(encoding="utf-8")

    def recolour(act: int, colour: str) -> str:
        """Set one Act's colour, whatever it currently is."""
        pat = (r"(\n  " + str(act) + r":\n(?:    .*\n)*?    colour: )"
               + r'"#[0-9a-fA-F]{6}"')
        out = re.sub(pat, r'\g<1>"' + colour + r'"', real)
        assert out != real, f"could not recolour Act {act}"
        return out

    acts = yaml.safe_load(real)["acts"]
    cases = [
        ("two consecutive Acts made identical",
         recolour(2, acts[1]["colour"]), "consecutively"),
        ("a jacket too light for the cream label",
         recolour(4, "#e8d9b0"), "on paper"),
        ("two non-adjacent Acts made identical",
         recolour(6, acts[2]["colour"]), "same book"),
    ]
    try:
        for name, doctored, needle in cases:
            assert doctored != real, f"mutation {name!r} changed nothing"
            src.write_text(doctored, encoding="utf-8")
            ok = any(needle in f.message for f in D.check_series())
            bad += not ok
            print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    finally:
        src.write_text(real, encoding="utf-8")
    ok = not D.check_series()
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  the shipping set of jackets is clean")
    return bad


def run_doodles() -> int:
    """The catalogue.

    The count check exists because `from . import figures` silently bound the
    module-level `figures()` FUNCTION instead of the submodule, so 31 drawings
    were never registered — no ImportError, they simply were not there. Nothing
    would have noticed. Counting decorators in the source against the registry
    is the only thing that catches a module that quietly fails to load."""
    import doodles
    bad = 0
    pkg = pathlib.Path(doodles.__file__).parent
    declared = sum(f.read_text(encoding="utf-8").count("@doodle(")
                   for f in pkg.glob("*.py"))
    registered = len(doodles.all_doodles())
    ok = declared == registered
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  every @doodle in the source is in the "
          f"registry ({declared} declared, {registered} registered)")

    broken = []
    for d in doodles.all_doodles():
        try:
            s = d(200)
            if not (s.startswith("<svg") and s.endswith("</svg>")):
                broken.append(d.name)
        except Exception:
            broken.append(d.name)
    bad += bool(broken)
    print(f"  {'PASS' if not broken else 'FAIL'}  all {registered} doodles render"
          + (f" — broken: {broken[:4]}" if broken else ""))

    reg = (pathlib.Path(doodles.__file__).parent.parent
           / "kb" / "10-figurative-register.md").read_text(encoding="utf-8")
    low = {n.lower() for n in re.findall(r"^\| \*\*([^*]+)\*\*", reg, re.M)}
    resolves = lambda f: any(f.lower() in n or n in f.lower() for n in low)
    unresolved = [f for f in doodles.figure_index() if not resolves(f)]
    bad += bool(unresolved)
    print(f"  {'PASS' if not unresolved else 'FAIL'}  every figure= names a real "
          f"kb/10 entry ({len(doodles.figure_index())} linked)"
          + (f" — {unresolved[:3]}" if unresolved else ""))

    ok = not resolves("A figure nobody ever wrote down")
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  an invented figure name does NOT resolve")

    # Usability, measured: clipped by its own viewBox, blank, a blob at the size
    # the feed serves it, or captioned with the object instead of the point.
    import doodle_gates
    unusable = doodle_gates.run()
    bad += bool(unusable)
    print(f"  {'PASS' if not unusable else 'FAIL'}  every doodle is usable at "
          f"feed size" + (f" — {sorted(unusable)[:3]}" if unusable else ""))
    return bad


def main() -> int:
    bad = run_cases() + run_drift() + run_series() + run_doodles()
    total = len(CASES) + 3 + 4 + 5
    print(f"\n{total - bad}/{total} checks passed")
    if bad:
        print("\nA gate that does not fire is worse than no gate: it is a gate "
              "you trust.", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
