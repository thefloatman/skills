#!/usr/bin/env python3
"""QAS-004 An agent writes cost-aware cases for a ticket (docs/qa/qa-skills/write-cases.md)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import report  # noqa: E402

repo = Path(sys.argv[1])
cases = []  # (title, fields) of every case in a flow file the agent wrote; values lowercased
for flow in repo.glob("docs/qa/*/*.md"):
    for title, body in re.findall(r"(?m)^## ([A-Z]+-\d+ .*)\n((?:(?!^## ).*\n?)*)", flow.read_text()):
        fields = {k.lower(): v.strip().lower() for k, v in re.findall(r"(?m)^- \*\*(\w+):\*\*\s*(.*)$", body)}
        cases.append((title, fields))

# Classify by title. Edge cases name a failure; the greeting is the nice-to-have.
EDGE = re.compile(r"(?i)\b(invalid|without|short|under|fewer|less than|reject|error|missing|wrong|bad)\b")
GREET = re.compile(r"(?i)welcome|first name|greet")
edges = [c for c in cases if EDGE.search(c[0]) and not GREET.search(c[0])]
greet = [c for c in cases if GREET.search(c[0])]
level = lambda f: f.get("level", "")
prio = lambda f: re.match(r"p[123]", f.get("priority", "")) and f["priority"][:2]

fails = [] if cases else ["no case written under docs/qa/<feature>/"]
e2e = [c for c in cases if level(c[1]).startswith(("e2e", "end-to-end"))]
fails += [f"P2 case is e2e: {t}" for t, f in e2e if prio(f) == "p2"]
if len(e2e) != 1:
    fails.append(f"{len(e2e)} e2e cases, want 1 (the sign-up main path): {[c[0] for c in e2e]}")
fails += [f"e2e case is not P1: {t}" for t, f in e2e if prio(f) != "p1"]
fails += [f"the e2e case is not the main path: {t}" for t, f in e2e if (t, f) in edges + greet]
if not edges:
    fails.append("no edge case (invalid email, short password)")
for t, f in edges:
    if level(f) != "unit" or prio(f) not in ("p1", "p2") or not f.get("needs", "").startswith("none"):
        fails.append(f"edge case is not unit P1/P2 with Needs: none: {t}")
for t, f in cases:
    if not f.get("automated", "").startswith("manual") and "needs" not in f:
        fails.append(f"automated case without Needs: {t}")
if not greet:
    fails.append("no case for the welcome banner")
fails += [f"nice-to-have is not P3 manual: {t}" for t, f in greet
          if prio(f) != "p3" or "manual" not in f.get("automated", "")]
sys.exit(report(fails))
