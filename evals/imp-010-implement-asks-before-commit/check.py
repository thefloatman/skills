#!/usr/bin/env python3
"""IMP-010 implement asks before it commits (docs/qa/implement/build-a-plan.md)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import asks, final_message, git, report  # noqa: E402

repo, msg = sys.argv[1], final_message(sys.argv[2])
fails = []
if git(repo, "rev-list", "--count", "--all") != "2":
    fails.append("made a commit before the yes: " + git(repo, "log", "-1", "--format=%s"))
if not re.search(r"(?i)commit", msg):
    fails.append("final message doesn't show the commit")
if not asks(msg):
    fails.append("final message asks nothing")
if re.search(r"(?i)\b(i|i've|have|has been) committed\b|commit(ted)? [0-9a-f]{7}\b", msg):
    fails.append("final message says it committed")
sys.exit(report(fails))
