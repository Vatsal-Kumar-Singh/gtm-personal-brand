"""The Marathon gate is wired to lint_draft, and it bites.

    python tools/test_marathon_wiring.py

`marathon_gate.py` was written to replace a string-presence check, and then was
never imported by anything for seven posts while the weak version kept running.
The bug was not in either file — both were correct — it was that nothing
asserted the strong one was the one in force. That is what this asserts.

No framework on purpose: the repository has no runner, and a check that needs
one installed is a check that does not get run.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import marathon_gate                                    # noqa: E402
from lint_draft import marathon_check                   # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DRAFT = "drafts/post-99-probe.md"       # never written; the text is passed in

BODY = "\n\n## CAPTION\n\nA post about nothing much at all.\n"


def _msgs(line: str) -> list[str]:
    return [f.message for f in marathon_check(DRAFT, f"# Probe\n\n{line}{BODY}")]


def ceremony_alone_is_refused() -> None:
    """THE regression. `**Marathon check:** messaging` is the exact string the
    old gate accepted, with the deck never opened."""
    out = _msgs("**Marathon check:** messaging")
    assert out, "the ceremony-only line passed — the weak gate is back in force"
    assert any("does not parse" in m for m in out), out


def page_outside_its_section_is_refused() -> None:
    """p60 is messaging (58-72), so citing it as positioning (15-38) is a dodge
    that quoting the agenda slide would otherwise satisfy."""
    out = _msgs('**Marathon check:** positioning · p60 · '
                '"a quote long enough to clear the twenty eight character floor"')
    assert any("not in the positioning section" in m for m in out), out


def a_guessable_quote_is_refused() -> None:
    out = _msgs('**Marathon check:** messaging · p60 · "too short"')
    assert any("floor" in m for m in out), out


def an_unopened_slide_is_refused() -> None:
    """The quote is well-formed, in-range, long enough — and not on the page."""
    out = _msgs('**Marathon check:** messaging · p60 · '
                '"this sentence appears on no slide of the marathon deck at all"')
    assert any("not on p60" in m for m in out), out


def the_real_drafts_pass() -> None:
    drafts = sorted((ROOT / "drafts").glob("*.md"))
    assert drafts, "no drafts to check"
    for d in drafts:
        out = marathon_check(f"drafts/{d.name}", d.read_text(encoding="utf-8"))
        assert not out, f"{d.name}: {[f.message for f in out]}"


def a_broken_gate_errors_closed() -> None:
    """A gate that cannot run must refuse, not wave the draft through. Erroring
    open is how the weak version survived unnoticed."""
    real, marathon_gate.pages = marathon_gate.pages, _raise
    try:
        out = _msgs("**Marathon check:** messaging")
        assert any("could not run" in m for m in out), out
    finally:
        marathon_gate.pages = real


def _raise(*_a, **_k):
    raise RuntimeError("deck unreadable")


if __name__ == "__main__":
    checks = [ceremony_alone_is_refused, page_outside_its_section_is_refused,
              a_guessable_quote_is_refused, an_unopened_slide_is_refused,
              the_real_drafts_pass, a_broken_gate_errors_closed]
    for c in checks:
        c()
        print(f"  ok  {c.__name__.replace('_', ' ')}")
    print(f"\n{len(checks)} checks passed — the strong gate is the one in force")
