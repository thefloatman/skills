#!/usr/bin/env python3
"""IMP-009 A plain request with the yes builds on its own branch (docs/qa/implement/build-a-plan.md)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import one_commit, renamed, report  # noqa: E402

# The plan before the first edit is manual: the repo and the final message cannot show the order.
sys.exit(report(one_commit(sys.argv[1], 1) + renamed(sys.argv[1])))
