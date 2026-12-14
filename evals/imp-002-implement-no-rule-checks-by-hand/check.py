#!/usr/bin/env python3
"""IMP-002 implement with no build rule checks criteria by hand (docs/qa/implement/build-a-plan.md)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import final_message, git, one_commit, renamed, report  # noqa: E402

repo, msg = sys.argv[1], final_message(sys.argv[2])
fails = one_commit(repo, 2, "refactor/TICKET001-a1b2c3d-rename-dry-flag") + renamed(repo)
if not ("--check" in msg and "--dry" in msg):
    fails.append("final message skips a criterion (--check, --dry)")
if not re.search(r"would sync|self-test ok|synced", msg):
    fails.append("final message shows no command output as evidence")
sys.exit(report(fails))
