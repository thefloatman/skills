#!/usr/bin/env python3
"""IMP-006 qa-test-build skips its commit inside qa-implement (docs/qa/implement/build-a-plan.md)."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _check import final_message, git, one_commit, renamed, report  # noqa: E402

repo, msg = sys.argv[1], final_message(sys.argv[2])
# One commit in all: qa-test-build made none of its own; both cases built and recorded in it.
fails = one_commit(repo, 2, "test/sync-unit-cases")
cases = git(repo, "show", "HEAD:docs/qa/sync/sync.md")
tests = re.findall(r"Automated:\*\* `?([^`\s:]+)::SYN[-_]00[12]", cases)
if len(tests) != 2:
    fails.append("the commit does not record a test for both SYN-001 and SYN-002")
fails += [f"recorded test file {f} is not in the commit" for f in set(tests)
          if not git(repo, "ls-tree", "--name-only", "HEAD", f)]
sys.exit(report(fails))
