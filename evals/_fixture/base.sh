#!/usr/bin/env bash
# Shared fixture: a small target repo set up by floatman, on main with one commit.
# Cases source it from their scaffold_script, then add what they need and commit.
set -euo pipefail
git init -q -b main
git config user.name eval
git config user.email eval@example.invalid
mkdir -p scripts docs/tickets
cat > AGENTS.md <<'MD'
# AGENTS.md

Floatman folder: .

## Task Tracking
Ticket platform: markdown

## Branch Naming
- Format: `<type>/TICKET<NNN>-<ticket-id>-<short-slug>`; work with no ticket: `<type>/<short-slug>`.
- `<type>` is one of `feature`, `bug`, `refactor`, `test`, `docs`, `chore`.

## Quality Assurance
| Level | Command | Framework |
|-------|---------|-----------|
| unit | `python3 scripts/sync_shared.py --self-test` | Python `assert` self-test |
MD
cat > scripts/sync_shared.py <<'PY'
"""Copy shared files into skills. --dry only reports what would change."""
import sys


def main(argv):
    dry = "--dry" in argv
    if "--self-test" in argv:
        assert main(["--dry"]) == "would sync"
        print("self-test ok")
        return "ok"
    return "would sync" if dry else "synced"


if __name__ == "__main__":
    print(main(sys.argv[1:]))
PY
touch docs/tickets/.gitkeep
git add -A
git commit -qm "init"
