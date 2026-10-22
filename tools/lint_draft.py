"""Gate a draft against the register's rules.

The register says what is true. This says no.

Two modes:

    python tools/lint_draft.py drafts/post-04.md      # CLI, exit 1 on error
    python tools/lint_draft.py --hook                 # Claude Code hook, stdin JSON, exit 2 to deny
    python tools/lint_draft.py --selfcheck            # rules.yml vs the register

Every run does the selfcheck first. If kb/10-figurative-register.md and
tools/rules.yml have drifted apart, nothing lints until they agree - which is
what stops a figure being added to the register without a rule to enforce it.
"""
from __future__ import annotations

import json
import os
import re
import sys
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
RULES = ROOT / "tools" / "rules.yml"

# The register is full of em-dashes and Devanagari; a cp1252 console is not.
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except AttributeError:
        pass

# Files that carry outward-facing copy. Everything else is machinery.
# content/ holds carousel slide copy, which ships to LinkedIn exactly like post
# copy does. It used to live inside the renderer, where nothing gated it.
LINTED = ("drafts/", "out/", "content/")
LINTED_SUFFIX = (".md", ".txt", ".yml", ".yaml")

# Slide-spec keys that carry prose. Everything else in a spec is machinery —
# hex colours, doodle names, pixel widths — and must not reach the number gate.
COPY_KEYS = ("title", "strap", "heading", "lines", "caption", "kicker", "note")


@dataclass
class Finding:
    severity: str
    rule: str
    line: int
    excerpt: str
    message: str

    def render(self) -> str:
        mark = "ERROR" if self.severity == "error" else "warn "
        return (f"  {mark}  line {self.line}: {self.rule}\n"
                f"         > {self.excerpt}\n"
                f"         {self.message}")


# --- register parsing -------------------------------------------------------
# rules.yml is not a second source of truth. These readers pull the same facts
# out of the register so the two can be compared.

def _section(text: str, start: str, *ends: str) -> str:
    """Slice from `start` to whichever of `ends` comes first."""
    i = text.find(start)
    if i == -1:
        return ""
    stops = [j for j in (text.find(e, i + len(start)) for e in ends) if j != -1]
    return text[i:min(stops)] if stops else text[i:]


def register_part4_figures(text: str) -> list[str]:
    """Bolded first-column entries in Part IV."""
    part = _section(text, "# Part IV", "# Part V")
    return [m.group(1).strip()
            for m in re.finditer(r"^\|\s*\*\*(.+?)\*\*\s*\|", part, re.M)]


def register_slang(text: str, heading: str) -> list[str]:
    part = _section(text, heading, "\n### ", "\n# Part", "\n---")
    terms: list[str] = []
    for m in re.finditer(r"\*\*(.+?)\*\*", part):
        terms.extend(t.strip() for t in m.group(1).split("·"))
    # Bolded lead-ins ("Never on this account:") are prose, not terms.
    return [t for t in terms if t and not t.endswith(":")]


def register_banned(text: str) -> list[str]:
    part = _section(text, "## Banned", "This is not taste")  # the list, not the evidence para
    body = part.split("\n\n", 1)[1] if "\n\n" in part else ""
    return [t.strip(" .\n") for t in body.replace("\n", " ").split("·") if t.strip(" .\n")]


def register_log(text: str) -> list[tuple[str, date | None]]:
    """The 'In use so far' table: (figure, date if the row carries one)."""
    part = _section(text, "## In use so far", "## Sources")
    rows: list[tuple[str, date | None]] = []
    for line in part.splitlines():
        if not line.startswith("|") or line.startswith("|---") or "Line as published" in line:
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 2:
            continue
        when = None
        for cell in cells:
            m = re.search(r"\b(\d{4}-\d{2}-\d{2})\b", cell)
            if m:
                when = datetime.strptime(m.group(1), "%Y-%m-%d").date()
                break
        rows.append((cells[1], when))
    return rows


def _numkey(s: str) -> str:
    """Normalise a number token so a draft and the register can be compared.

    '$4.5K' -> '4.5k'   '20,000+' -> '20000'   '2.3 %' -> '2.3%'
    Substring matching is wrong here: '9.9' occurs inside plenty of unrelated
    figures, which is how an unregistered number used to slip through.
    """
    return s.lower().replace(",", "").replace(" ", "").replace("$", "").rstrip("+")


def _numbers_in(text: str, patterns: list[str], spans: bool = False):
    """Claim-shaped numbers, longest match wins where patterns overlap."""
    out: list[re.Match] = []
    for pat in patterns:
        out.extend(re.finditer(pat, text))
    out.sort(key=lambda m: (m.start(), -(m.end() - m.start())))
    kept: list[re.Match] = []
    for m in out:
        if kept and m.start() < kept[-1].end():
            continue
        kept.append(m)
    return kept if spans else [m.group(0).strip() for m in kept]


def _strip_markup(s: str) -> str:
    """Slide copy carries a little HTML. The rules are about the words."""
    s = re.sub(r"<br\s*/?>", " ", s, flags=re.I)
    s = re.sub(r"</?[a-z][^>]*>", "", s, flags=re.I)
    return (s.replace("&ldquo;", '"').replace("&rdquo;", '"')
             .replace("&rsquo;", "'").replace("&amp;", "&")
             .replace("&rarr;", "->").replace("&#58;", ":").replace("&nbsp;", " "))


def _harvest(node, out: list[str]) -> None:
    """Pull prose out of a slide spec, ignoring machinery."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k in COPY_KEYS:
                _harvest_text(v, out)
            elif isinstance(v, (dict, list)):
                _harvest(v, out)
    elif isinstance(node, list):
        for v in node:
            _harvest(v, out)


def _harvest_text(v, out: list[str]) -> None:
    if isinstance(v, str):
        out.append(_strip_markup(v))
    elif isinstance(v, list):
        for x in v:
            _harvest_text(x, out)


def copy_of(path: str, text: str) -> str:
    """The lintable prose in a file. YAML specs give up only their copy keys."""
    if not path.replace("\\", "/").endswith((".yml", ".yaml")):
        return text
    try:
        spec = yaml.safe_load(text)
    except yaml.YAMLError:
        return text          # malformed: lint it raw rather than skip it
    lines: list[str] = []
    _harvest(spec, lines)
    return "\n\n".join(lines)


def _norm(s: str) -> str:
    """Strip regex furniture and punctuation so a rule can be compared to prose."""
    s = re.sub(r"\\b|\\s|\\.|[\\^$*+?()\[\]{}|]", " ", s)
    s = re.sub(r"[^a-z0-9/ ]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()


# --- selfcheck --------------------------------------------------------------

def selfcheck(rules: dict, register: str) -> list[str]:
    problems: list[str] = []

    # 1. Every rule names a figure that exists in the register.
    reg_figures = register_part4_figures(register)
    reg_norm = {_norm(f) for f in reg_figures}
    ruled = {_norm(m["figure"]) for m in rules["myths"]}
    for m in rules["myths"]:
        if _norm(m["figure"]) not in reg_norm:
            problems.append(
                f"rules.yml names a figure the register does not have: {m['figure']!r}")

    # 2. Every Part IV figure has a rule. This is the load-bearing direction:
    #    you cannot add a myth to the register and leave it unenforced.
    for f in reg_figures:
        if _norm(f) not in ruled:
            problems.append(
                f"register Part IV has {f!r} with no rule in tools/rules.yml")

    # 3. Slang lists agree.
    for heading, key in (("### Dead or ironic-only", "dead"),
                         ("### Current but wrong register", "wrong_register")):
        listed = register_slang(register, heading)
        cfg = rules["slang"][key]
        covered = [_norm(t) for t in cfg["terms"]]
        skipped = {_norm(s["term"]) for s in cfg.get("skip", [])}
        for term in listed:
            n = _norm(term)
            if n in skipped:
                continue
            if not any(c and c in n for c in covered):
                problems.append(
                    f"register lists slang {term!r} ({key}) with no rule and no declared skip")

    # 4. Banned list agrees.
    listed = register_banned(register)
    b = rules["banned"]
    covered = [_norm(p) for p in b["phrases"]]
    covered += [_norm(p) for p in b["soft"]["phrases"]]
    skipped = {_norm(s["term"]) for s in b.get("skip", [])}
    for term in listed:
        n = _norm(term)
        if n in skipped or "construction" in n:
            continue
        if not any(c and c in n for c in covered):
            problems.append(f"register bans {term!r} with no rule and no declared skip")

    return problems


# --- linting ----------------------------------------------------------------

_SENT = re.compile(r"(?<=[.!?])\s+|\n\n+")


def _sentences(text: str) -> list[tuple[int, int, str]]:
    """(start, end, text) for each sentence, offsets into the original."""
    out, pos = [], 0
    for m in _SENT.finditer(text):
        out.append((pos, m.start(), text[pos:m.start()]))
        pos = m.end()
    if pos < len(text):
        out.append((pos, len(text), text[pos:]))
    return out


def _hedged(text: str, at: int, hedges: list[str]) -> bool:
    """A hedge in the same sentence, or the one either side, covers the claim."""
    sents = _sentences(text)
    for i, (start, end, _) in enumerate(sents):
        if start <= at < end:
            window = " ".join(s[2] for s in sents[max(0, i - 1): i + 2])
            return any(re.search(h, window, re.I) for h in hedges)
    return False


def _line_of(text: str, at: int) -> int:
    return text.count("\n", 0, at) + 1


def _excerpt(text: str, m: re.Match) -> str:
    a, b = max(0, m.start() - 35), min(len(text), m.end() + 35)
    s = text[a:b].replace("\n", " ")
    return ("…" if a else "") + s.strip() + ("…" if b < len(text) else "")


def lint(text: str, rules: dict, register: str, today: date) -> list[Finding]:
    found: list[Finding] = []
    hedges = rules["hedges"]

    # Part IV — myths, contested effects, bad attributions.
    for myth in rules["myths"]:
        for pat in myth["patterns"]:
            for m in re.finditer(pat, text, re.I):
                if _hedged(text, m.start(), hedges):
                    continue
                found.append(Finding(
                    myth.get("severity", "error"),
                    f"Part IV — {myth['figure']}",
                    _line_of(text, m.start()), _excerpt(text, m),
                    myth["correction"].strip() +
                    "  (Hedge it — 'the story goes' — or use the corrected version.)"))

    # Part VI — banned filler.
    b = rules["banned"]
    for pat in b["phrases"] + b["constructions"]:
        for m in re.finditer(pat, text, re.I):
            found.append(Finding(b["severity"], "Part VI — banned filler",
                                 _line_of(text, m.start()), _excerpt(text, m),
                                 "Filler, not a figure. Reaching for one of these is "
                                 "the tell that no figure was looked for."))
    for pat in b["soft"]["phrases"]:
        for m in re.finditer(pat, text, re.I):
            found.append(Finding(b["soft"]["severity"], "Part VI — banned filler",
                                 _line_of(text, m.start()), _excerpt(text, m),
                                 "'strategic' as an adjective is on the banned list."))

    # Part V — slang.
    s = rules["slang"]
    for key, label in (("dead", "dead or ironic-only"),
                       ("wrong_register", "wrong register for this account")):
        for term in s[key]["terms"]:
            for m in re.finditer(rf"\b{term}\b", text, re.I):
                found.append(Finding(s[key]["severity"], f"Part V — slang ({label})",
                                     _line_of(text, m.start()), _excerpt(text, m),
                                     "Recorded in the register, not for use in a post."))

    first_line = text.split("\n", 1)[0]
    hits: list[re.Match] = []
    for term in s["allowed"]["terms"]:
        hits.extend(re.finditer(term, text, re.I))
        if s["allowed"]["not_in_first_line"]:
            for m in re.finditer(term, first_line, re.I):
                found.append(Finding("error", "Part V — slang in the headline", 1,
                                     _excerpt(text, m),
                                     "Never in a headline."))
    if len(hits) > s["allowed"]["max_per_post"]:
        m = hits[s["allowed"]["max_per_post"]]
        found.append(Finding("error", "Part V — more than one slang term",
                             _line_of(text, m.start()), _excerpt(text, m),
                             f"{len(hits)} slang terms; the limit is "
                             f"{s['allowed']['max_per_post']} per post."))

    # Part VI — the shipped log and the re-cut window.
    r = rules["reuse"]
    for figure, when in register_log(register):
        bare = re.sub(r"^(the|a|an)\s+", "", figure.strip().strip("*"), flags=re.I)
        if not bare:
            continue
        for m in re.finditer(re.escape(bare), text, re.I):
            if when is None:
                msg = (f"Already shipped, and the log row carries no date, so the "
                       f"{r['window_weeks']}-week window cannot be computed. Date the "
                       f"row in the register or pick another figure.")
            else:
                clear = when + timedelta(weeks=r["window_weeks"])
                if today >= clear:
                    continue
                msg = (f"Shipped {when.isoformat()}. Clear to re-cut from "
                       f"{clear.isoformat()}, not before.")
            found.append(Finding(r["severity"], "Part VI — re-cut window",
                                 _line_of(text, m.start()), _excerpt(text, m), msg))
            break

    # CLAUDE.md rule 1 — no number reaches a draft unregistered.
    n = rules["numbers"]
    claims = (ROOT / rules["claim_register"]).read_text(encoding="utf-8")
    # Split the register by rating. Presence is not approval: a 🔴 row records
    # that a number must never ship, so matching one has to fail, not pass.
    registered: set[str] = set()
    forbidden: dict[str, str] = {}
    for row in claims.splitlines():
        keys = {_numkey(t) for t in _numbers_in(row, n["patterns"])}
        if "🔴" in row:
            claim = row.strip("| ").split("|")[0].strip()[:70]
            for k in keys:
                forbidden.setdefault(k, claim)
        else:
            registered.update(keys)
    for k in registered:          # the same value on a sound row elsewhere
        forbidden.pop(k, None)    # is a legitimate use, not a 🔴 one
    allowed = {_numkey(t) for t in re.findall(rf"{n['escape_hatch']}\s+(\S+)", text)}
    demote = re.compile(n["context_demote"])
    lines = text.splitlines()
    for m in _numbers_in(text, n["patterns"], spans=True):
        raw = m.group(0).strip()
        key = _numkey(raw)
        ln = _line_of(text, m.start())
        if key in forbidden and key not in allowed:
            # Warn, not block. The gate matches a *value*, and a value cannot
            # identify a claim — "roughly 200 words removed" is not the 🔴
            # "200–500 followers/month". A hard error here blocks honest copy
            # often enough that the gate gets switched off, which costs more
            # than the miss. So: surface it, name the row, let a human rule.
            found.append(Finding(
                "warn", "CLAUDE.md rule 1 — value sits on a 🔴 row", ln,
                _excerpt(text, m),
                f"{raw!r} also appears on a 🔴 row in internal/claim-register.md "
                f"({forbidden[key]}). If that is the claim you mean, cut it — 🔴 "
                f"never ships. If it is a different number that happens to match, "
                f"carry on."))
            continue
        if key in allowed or key in registered:
            continue
        # A line discussing the draft's own length is metadata, not a claim —
        # but it is demoted, never dropped, so a real claim there stays visible.
        # The window is this line and the next, because a number and its unit
        # are routinely split by a wrap.
        window = " ".join(lines[ln - 1:ln + 1]) if ln <= len(lines) else ""
        meta = bool(demote.search(window))
        found.append(Finding(
            "warn" if meta else n["severity"],
            "CLAUDE.md rule 1 — unregistered number",
            ln, _excerpt(text, m),
            (f"{raw!r} sits on a line about the draft's own length or geometry, "
             f"so it is not checked against the register. Confirm it is metadata, "
             f"not a claim."
             if meta else
             f"{raw!r} is not in internal/claim-register.md. Register it, cut it, "
             f"or mark it `{n['escape_hatch']} {raw}`.")))

    # Overlapping patterns for one figure are one problem, not three.
    seen: set[tuple[str, int]] = set()
    unique = []
    for f in found:
        key = (f.rule, f.line)
        if key in seen:
            continue
        seen.add(key)
        unique.append(f)
    unique.sort(key=lambda f: (f.severity != "error", f.line))
    return unique


# --- entry points -----------------------------------------------------------

def _load() -> tuple[dict, str]:
    rules = yaml.safe_load(RULES.read_text(encoding="utf-8"))
    register = (ROOT / rules["register"]).read_text(encoding="utf-8")
    return rules, register


def _is_linted(path: str) -> bool:
    p = path.replace("\\", "/")
    return (any(seg in p for seg in LINTED)
            and p.endswith(LINTED_SUFFIX)
            and "/internal/" not in p)


def _report(findings: list[Finding], label: str, stream) -> int:
    errors = [f for f in findings if f.severity == "error"]
    if not findings:
        print(f"clean: {label}", file=stream)
        return 0
    print(f"\n{label}", file=stream)
    for f in findings:
        print(f.render(), file=stream)
    print(f"\n{len(errors)} error(s), {len(findings) - len(errors)} warning(s)\n",
          file=stream)
    return 1 if errors else 0



MARATHON_RULE = "kb/11 — GTM Marathon check"


def marathon_check(path: str, text: str) -> list[Finding]:
    """Delegates to tools/marathon_gate.py, which enforces by construction.

    This function used to test that the string `**Marathon check:**` appeared in
    the draft. That checks the ceremony, not the reading — `**Marathon check:**
    messaging` passed without the deck ever being opened, which is the exact
    failure the check exists to stop, and how post 7 shipped the opposite of
    slide 63. `marathon_gate.py` replaced it with a verbatim quote validated
    against the sealed slide text for the cited page, and was then never wired
    into anything; the weak version kept running on every write. This is the
    wiring.
    """
    if not path.replace("\\", "/").split("/")[-2:][0].startswith("draft"):
        return []
    if not path.lower().endswith(".md"):
        return []

    lines = text.splitlines()
    n = next((i + 1 for i, l in enumerate(lines) if "**Marathon check:**" in l), 1)
    excerpt = lines[n - 1].strip()[:70] if lines else path.split("/")[-1]

    try:
        import marathon_gate
        problems = (marathon_gate.check_seal()
                    + marathon_gate.check_draft(Path(path),
                                                marathon_gate.pages(), text))
    except Exception as exc:
        # A gate that cannot run must not wave the draft through. Erroring open
        # is how the weak version survived unnoticed for seven posts.
        return [Finding("error", MARATHON_RULE, 1, path.split("/")[-1],
                        f"the Marathon gate could not run "
                        f"({exc.__class__.__name__}: {exc}). Repair "
                        f"tools/marathon_gate.py or its sources before drafting.")]

    return [Finding("error", MARATHON_RULE, n, excerpt, p) for p in problems]



def figure_check(path: str, text: str) -> list[Finding]:
    """Every draft records which kb/10 figure it considered.

    The byline skill says look for a figure before writing a plain sentence.
    That was advice, so it got skipped. `none` is a legitimate answer — plain is
    a real outcome — but it has to be written down, which makes skipping a
    visible decision rather than an omission.
    """
    parts = path.replace("\\", "/").split("/")
    if len(parts) < 2 or not parts[-2].startswith("draft") \
            or not path.lower().endswith(".md"):
        return []
    if "**figure check:**" not in text.lower():
        return [Finding("error", "kb/10 — figurative register", 1,
                        parts[-1],
                        "no `**Figure check:**` line. Name the kb/10 figure "
                        "this post considered and whether it was used or "
                        "rejected on fit, or `none · <why plain is right "
                        "here>`.")]
    line = next(l for l in text.splitlines() if "**Figure check:**" in l)
    if len(line.split("**Figure check:**")[1].strip()) < 25:
        return [Finding("error", "kb/10 — figurative register",
                        text.splitlines().index(line) + 1, line.strip()[:70],
                        "the figure check names nothing. Say which figure and "
                        "why it was used or rejected.")]
    return []


def voice(path: str, text: str) -> list[Finding]:
    """Does the shipped copy read like him, or like a language model?

    Flagged by Vatsal 2026-10-14: the captions were scoring high on AI
    detection and risk being suppressed. The thresholds live in
    `tools/voice_check.py` and are measured against his own shipped post 3
    caption, not chosen by taste. Run `voice_check.py --calibrate` to see the
    numbers they came from.

    An error, not a warning. A post that gets throttled was not published.
    """
    if "## FINAL" not in text:
        return []
    body = text.split("## FINAL", 1)[1].split("\n---", 1)[0]
    body = body.split("\n", 1)[1] if "\n" in body else body
    import pathlib as _pl
    sys.path.insert(0, str(_pl.Path(__file__).resolve().parent))
    import voice_check
    probs = voice_check.check(body)
    return [Finding("error", "voice — reads machine-written", 0, prob,
                    "Measured against his own post 3 caption, not chosen by "
                    "taste. `python tools/voice_check.py --calibrate` shows "
                    "the numbers. Contractions and one long winding sentence "
                    "are the two cheapest fixes.")
            for prob in probs]


def main(argv: list[str]) -> int:
    rules, register = _load()

    problems = selfcheck(rules, register)
    if problems:
        print("SELFCHECK FAILED — the register and tools/rules.yml disagree:",
              file=sys.stderr)
        for p in problems:
            print(f"  - {p}", file=sys.stderr)
        print("\nNothing lints until they agree. Fix one or the other.",
              file=sys.stderr)
        return 1
    if "--selfcheck" in argv:
        print(f"selfcheck ok: {len(rules['myths'])} figure rules, "
              f"{len(register_part4_figures(register))} Part IV figures in the register")
        return 0

    today = date.today()

    if "--hook" in argv:
        # Claude Code PreToolUse/PostToolUse. Exit 2 denies the call.
        try:
            payload = json.load(sys.stdin)
        except Exception:
            return 0
        ti = payload.get("tool_input", {}) or {}
        path = ti.get("file_path", "")
        if not _is_linted(path):
            return 0
        text = ti.get("content")
        if text is None:
            text = ti.get("new_string")
        if text is None:
            p = Path(path)
            text = p.read_text(encoding="utf-8") if p.exists() else ""
        if not text.strip():
            return 0
        findings = lint(copy_of(path, text), rules, register, today)
        findings += marathon_check(path, text)
        findings += figure_check(path, text)
        findings += voice(path, text)
        if not any(f.severity == "error" for f in findings):
            return 0
        _report(findings, f"BLOCKED — {path} fails the register's rules:", sys.stderr)
        print("These are enforced by tools/rules.yml, not by preference. Fix the copy "
              "or change the rule deliberately.", file=sys.stderr)
        return 2

    paths = [a for a in argv if not a.startswith("-")]
    if not paths:
        print(__doc__)
        return 0

    rc = 0
    for arg in paths:
        p = Path(arg)
        if not p.is_absolute():
            p = ROOT / arg
        if not p.exists():
            print(f"no such file: {arg}", file=sys.stderr)
            rc = 1
            continue
        raw = p.read_text(encoding="utf-8")
        # voice() belongs on BOTH paths. It was wired into the hook branch
        # only, so every CLI run reported clean while the gate sat there
        # working perfectly and never being called. A gate reachable by one
        # caller is a gate that passes for the other.
        rc |= _report(lint(copy_of(arg, raw), rules, register, today)
                      + marathon_check(arg, raw)
                      + figure_check(arg, raw)
                      + voice(arg, raw), f"{arg}:", sys.stdout)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
