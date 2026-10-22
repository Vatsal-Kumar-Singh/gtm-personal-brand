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
    path: str = "out/probe.md"   # which gates apply; see _errors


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
    # The gate this harness could not see. `**Marathon check:** messaging` is
    # the literal string the superseded version accepted, with the deck never
    # opened, and it is the shape post 7 shipped under.
    Case("GTM Marathon",
         "a Marathon check that performs the ceremony without the reading",
         "**Marathon check:** messaging"
         "\n\n## CAPTION\n\nThe list was the problem.\n",
         '**Marathon check:** messaging · p63 · "Use these six inputs to answer '
         'the buyer\'s three questions."'
         "\n\n## CAPTION\n\nThe list was the problem.\n",
         "drafts/probe.md"),
]


def _errors(text: str, path: str = "out/probe.md") -> list[L.Finding]:
    """`path` decides which gates apply, because `marathon_check` only looks at
    `drafts/`. The default deliberately is not a draft, so the cases above do not
    each need a Marathon check line to stay clean.

    That call is here because leaving it out is what let the weak gate survive:
    this harness verifies `lint()` alone, so the one gate it could not see was
    the one that had quietly been replaced by a string-presence test."""
    rules, register = L._load()
    return [f for f in L.lint(text, rules, register, TODAY)
                      + L.marathon_check(path, text)
            if f.severity == "error"]


def run_cases() -> int:
    bad = 0
    print("Gate verification — each gate broken on purpose.\n")
    for c in CASES:
        trips = _errors(c.trips, c.path)
        passes = _errors(c.passes, c.path)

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


def run_marathon() -> int:
    """The Marathon gate, on the axes a trips/passes pair cannot express.

    `run_cases` proves the gate fires. These prove it fires for the right
    reason — that the quote is checked against the page it claims, rather than
    any well-formed line being waved through, which is the whole difference
    between this gate and the one it replaced."""
    import marathon_gate
    print("\nThe Marathon gate — the quote is checked, not the ceremony.\n")
    bad = 0

    def probe(line: str) -> list[str]:
        return [f.message for f in L.marathon_check(
            "drafts/probe.md",
            f"# Probe\n\n{line}\n\n## CAPTION\n\nThe list was the problem.\n")]

    for why, line, needle in [
        ("a page outside the section it is cited under",
         'positioning · p60 · "a quote long enough to clear the twenty eight '
         'character floor"', "not in the positioning section"),
        ("a quote short enough to guess",
         'messaging · p60 · "too short"', "floor"),
        ("a verbatim quote that is on no such slide",
         'messaging · p60 · "this sentence appears on no slide of the marathon '
         'deck at all"', "not on p60"),
    ]:
        out = probe(f"**Marathon check:** {line}")
        ok = any(needle in m for m in out)
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  {why}")
        if not ok:
            print(f"        expected {needle!r}, got {out}")

    drafts = sorted((pathlib.Path(L.ROOT) / "drafts").glob("*.md"))
    dirty = {d.name: [f.message for f in
                      L.marathon_check(f"drafts/{d.name}",
                                       d.read_text(encoding="utf-8"))]
             for d in drafts}
    dirty = {k: v for k, v in dirty.items() if v}
    bad += bool(dirty)
    print(f"  {'PASS' if not dirty else 'FAIL'}  all {len(drafts)} shipping "
          f"drafts cite the deck" + (f" — {list(dirty)[:3]}" if dirty else ""))

    # A gate that cannot run must refuse. Erroring open is how the weak version
    # went seven posts without anyone noticing it was the one in force.
    real = marathon_gate.pages
    try:
        def boom(*_a, **_k):
            raise RuntimeError("deck unreadable")
        marathon_gate.pages = boom
        out = probe("**Marathon check:** messaging")
        ok = any("could not run" in m for m in out)
    finally:
        marathon_gate.pages = real
    bad += not ok
    print(f"  {'PASS' if ok else 'FAIL'}  a gate that cannot run errors closed")
    return bad


def run_verdict() -> int:
    """The independent verdict cannot be skipped or gone stale on.

    A judge you choose to run is a recommendation. The property that makes it
    construction is the fingerprint: a verdict is bound to the exact spec bytes
    and slide PNGs it saw, so editing anything afterwards stops the old pass
    counting. That is the only thing standing between "an agent looked once" and
    "an agent looked at THIS".
    """
    import json as _j, shutil, subprocess as _s, sys as _y
    R = pathlib.Path(__file__).resolve().parent.parent
    spec = R / "content" / "post-07.yml"
    if not spec.exists():
        print("  SKIP  no post-07.yml to check the verdict gate against")
        return 0
    real = spec.read_text(encoding="utf-8")
    jdir = R / "out" / "gauntlet" / "judge"
    keep = jdir.exists() and list(jdir.glob("*.json"))
    backup = {f: f.read_bytes() for f in (keep or [])}
    tmp = R / "out" / "_verdict_check.json"
    run = lambda: _s.run([_y.executable, "tools/design_gauntlet.py",
                          "content/post-07.yml", "--judge-model", ""],
                         capture_output=True, text=True, cwd=R)
    rec = lambda: _s.run([_y.executable, "tools/design_gauntlet.py",
                          "content/post-07.yml", "--record", str(tmp)],
                         capture_output=True, cwd=R)
    bad = 0
    try:
        shutil.rmtree(jdir, ignore_errors=True)
        cases = []
        cases.append(("an unjudged deck is not shippable", run().returncode == 1))
        # Every DRAWN slide, derived — a hand-written list of one was fine when
        # a single verdict covered the whole deck, and became unpassable the
        # moment verdicts went per-slide.
        import design_gauntlet as _dg
        drawn = sorted(_dg.slide_fingerprints(spec))
        # Every C-criterion answered: a bare {"verdict": "keep"} is exactly the
        # rubber stamp the completeness gate exists to refuse, so the fixture
        # has to look like a real verdict.
        cs = {c.id: {"pass": True, "note": ""} for c in _dg.RUBRIC
              if c.id.startswith("C")}
        ok_v = {"creator_agent": "maker", "judge_agent": "critic",
                "slides": [{"slide": n, "verdict": "keep", **cs} for n in drawn]}
        tmp.write_text(_j.dumps(ok_v), encoding="utf-8"); rec()
        cases.append(("a recorded passing verdict ships", run().returncode == 0))
        tmp.write_text(_j.dumps({**ok_v, "judge_agent": "maker"}),
                       encoding="utf-8"); rec()
        r = run()
        cases.append(("one entity that both made and judged is refused",
                      r.returncode == 1 and "both created and judged" in r.stdout))
        tmp.write_text(_j.dumps({"slides": ok_v["slides"]}),
                       encoding="utf-8"); rec()
        r = run()
        cases.append(("a verdict naming no entities is refused",
                      r.returncode == 1 and "does not name both" in r.stdout))
        tmp.write_text(_j.dumps(ok_v), encoding="utf-8"); rec()
        # Must mutate inside a SLIDE block: the fingerprint is per slide, so a
        # top-level key like `act:` correctly does not invalidate anything.
        m = re.search(r"\n    width: (\d+)", real)
        spec.write_text(real[:m.start()]
                        + "\n    width: " + str(int(m.group(1)) + 1)
                        + real[m.end():], encoding="utf-8")
        r = run()
        cases.append(("editing the deck invalidates the verdict",
                      r.returncode == 1 and "earlier versions" in r.stdout))
        spec.write_text(real, encoding="utf-8")
        tmp.write_text(_j.dumps({**ok_v,
                                 "slides": [{**s, "verdict": "replace"}
                                            if s["slide"] == drawn[0] else s
                                            for s in ok_v["slides"]]}),
                       encoding="utf-8")
        rec()
        r = run()
        cases.append(("a rejecting verdict blocks the ship",
                      r.returncode == 1 and "rejected" in r.stdout))
        for name, ok in cases:
            bad += not ok
            print(f"  {'PASS' if ok else 'FAIL'}  {name}")
    finally:
        spec.write_text(real, encoding="utf-8")
        tmp.unlink(missing_ok=True)
        shutil.rmtree(jdir, ignore_errors=True)
        for f, b in backup.items():
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(b)
    return bad


def run_construction() -> int:
    """The three habits that were prose in an agent definition until now.

    An agent can ignore a markdown file. These cannot be ignored: a deck with no
    recorded design options does not render clean, a draft with no figure check
    does not lint, and a verdict that answers no criterion is a rubber stamp and
    is refused.
    """
    import re as _re, subprocess as _s, sys as _y
    R = pathlib.Path(__file__).resolve().parent.parent
    bad = 0

    spec = R / "content" / "post-07.yml"
    # Restore from a side file, not just from memory. A timeout kills the
    # process mid-test, the `finally` never runs, and the repo is left holding
    # a deliberately broken spec — which is how post-07 ended up shipping
    # `chosen: Never offered`. Belt as well as braces.
    keep = R / "out" / "_verify_backup_post-07.yml"
    if keep.exists():
        spec.write_text(keep.read_text(encoding="utf-8"), encoding="utf-8")
        keep.unlink()
    real = spec.read_text(encoding="utf-8")
    keep.parent.mkdir(parents=True, exist_ok=True)
    keep.write_text(real, encoding="utf-8")
    gate = lambda: _s.run([_y.executable, "tools/design_gates.py",
                           "content/post-07.yml"], capture_output=True,
                          text=True, cwd=R).stdout
    try:
        spec.write_text(real.replace("chosen: Red-line split",
                                     "chosen: Never offered"), encoding="utf-8")
        ok = "not one of the treatments" in gate()
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  a creative pick that was never "
              f"offered is refused")
        spec.write_text(_re.sub(r"\ntreatments:\n(?:  - .*\n)+", "\n", real),
                        encoding="utf-8")
        ok = "fewer than 3 design treatments" in gate()
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  a deck with no recorded design "
              f"options is refused")
    finally:
        spec.write_text(real, encoding="utf-8")
        keep.unlink(missing_ok=True)

    d = R / "drafts" / "post-07-same-ad-both-jobs.md"
    draft = d.read_text(encoding="utf-8")
    try:
        d.write_text(draft.replace("**Figure check:**", "**Figure:**"),
                     encoding="utf-8")
        r = _s.run([_y.executable, "tools/lint_draft.py", str(d)],
                   capture_output=True, text=True, cwd=R)
        ok = "figurative register" in r.stdout
        bad += not ok
        print(f"  {'PASS' if ok else 'FAIL'}  a draft that never consulted the "
              f"figurative register is refused")
    finally:
        d.write_text(draft, encoding="utf-8")
    return bad


def _lock():
    """This suite EDITS content/post-07.yml in place and restores a snapshot.

    Two runs at once therefore corrupt the spec: the second takes its snapshot
    while the first has the file deliberately broken, then restores that. It is
    how post-07 once ended up shipping `chosen: Never offered`, and it happened
    again during the round-4 pass. "Do not run it concurrently" is a note in a
    report nobody reads at the moment it matters, so the file enforces it.

    A killed run leaves the lock behind, and a lock that blocks the suite for
    ever is a worse failure than the one it prevents — so it goes stale.
    """
    import os, time
    R = pathlib.Path(__file__).resolve().parent.parent
    lk = R / "out" / "_verify_gates.lock"
    lk.parent.mkdir(parents=True, exist_ok=True)
    if lk.exists() and time.time() - lk.stat().st_mtime > 1800:
        lk.unlink()                      # stale: a run was killed
    try:
        fd = os.open(lk, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
    except FileExistsError:
        print(f"  REFUSED  another verify_gates run holds {lk.name}.\n"
              f"           It rewrites content/post-07.yml; running two at "
              f"once corrupts the spec.\n"
              f"           Delete the lock only if you are sure no run is "
              f"live.", file=sys.stderr)
        return None
    os.write(fd, str(os.getpid()).encode())
    os.close(fd)
    return lk


def main() -> int:
    lk = _lock()
    if lk is None:
        return 1
    try:
        return _run_all()
    finally:
        lk.unlink(missing_ok=True)


def _run_all() -> int:
    bad = (run_cases() + run_drift() + run_series() + run_doodles()
           + run_marathon() + run_verdict()
           + run_construction())
    total = len(CASES) + 3 + 4 + 5 + 4 + 5 + 6 + 3
    print(f"\n{total - bad}/{total} checks passed")
    if bad:
        print("\nA gate that does not fire is worse than no gate: it is a gate "
              "you trust.", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
