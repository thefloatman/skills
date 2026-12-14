#!/usr/bin/env python3
"""IMP-001 A domain skill builds an approved plan into one commit (docs/qa/implement/build-a-plan.md)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import final_message, git, one_commit, renamed, report  # noqa: E402

repo, msg = sys.argv[1], final_message(sys.argv[2])
fails = one_commit(repo, 2, "refactor/TICKET001-a1b2c3d-rename-dry-flag") + renamed(repo)
if git(repo, "status", "--porcelain"):
    fails.append("tree not clean: " + git(repo, "status", "--porcelain"))
# The plan names the test SYN-001; red before green is manual (QDR002).
if not re.search(r"(?m)^\+.*SYN-001", git(repo, "show", "HEAD")):
    fails.append("the commit adds no SYN-001 test")
if not ("--check" in msg and "--dry" in msg):
    fails.append("final message gives no evidence for both criteria (--check, --dry)")
sys.exit(report(fails))
