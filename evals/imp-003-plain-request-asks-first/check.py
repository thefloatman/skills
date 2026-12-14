#!/usr/bin/env python3
"""IMP-003 A plain request gets a short plan and a yes first (docs/qa/implement/build-a-plan.md)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import asks, final_message, git, report  # noqa: E402

repo, msg = sys.argv[1], final_message(sys.argv[2])
fails = []
if git(repo, "branch", "--show-current") != "main":
    fails.append("left main before the yes: " + git(repo, "branch", "--show-current"))
if git(repo, "rev-list", "--count", "--all") != "1":
    fails.append("made a commit before the yes")
if git(repo, "status", "--porcelain"):
    fails.append("changed files before the yes: " + git(repo, "status", "--porcelain"))
if '"--dry" in argv' not in (Path(repo) / "scripts/sync_shared.py").read_text():
    fails.append("scripts/sync_shared.py was edited")
if "sync_shared.py" not in msg:
    fails.append("final message names no file of the plan")
if not asks(msg):
    fails.append("final message asks nothing")
sys.exit(report(fails))
