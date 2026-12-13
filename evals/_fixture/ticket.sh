#!/usr/bin/env bash
# Shared fixture, after base.sh: TICKET001 picked on its branch, with a plan docs-review approved.
set -euo pipefail
mkdir -p docs/qa/sync .plan
cat > docs/tickets/TICKET001-a1b2c3d-rename-dry-flag.md <<'MD'
---
id: a1b2c3d
title: TICKET001 - scripts: rename --dry to --check
status: open
labels: [type:refactor, subset:engineering, story:sync, scripts, in-progress]
created: 2026-12-13
---
As a maintainer, I want `sync_shared.py --check` instead of `--dry`, so the flag says what it does.

Acceptance:
- Given `scripts/sync_shared.py --check`, Then it returns "would sync" and changes nothing.
- Given `scripts/sync_shared.py --dry`, Then it is no longer accepted as the dry-run flag.

## Comments
MD
cat > docs/qa/sync/sync.md <<'MD'
# Sync: Check shared files

**Feature:** sync (`SYN`)

## SYN-001 --check reports without syncing

- **Level:** unit
- **Status:** active
- **Tickets:** TICKET001
- **Automated:** pending

**Steps**

1. Run `main(["--check"])`.

**Expected**

- It returns "would sync".
MD
cat > .plan/TICKET001.md <<'MD'
# TICKET001 plan (approved by docs-review)

## Steps
1. Rename the `--dry` flag to `--check` in `scripts/sync_shared.py` (docstring, parsing, self-test).

## Tests
- SYN-001 (unit, pending): in the `--self-test` block, assert `main(["--check"]) == "would sync"`,
  named in a comment `SYN-001 --check reports without syncing`.

## Checks
- `python3 scripts/sync_shared.py --self-test` prints `self-test ok`.
MD
echo ".plan/" >> .git/info/exclude
git add -A
git commit -qm "TICKET001: file ticket and case"
git switch -q -c refactor/TICKET001-a1b2c3d-rename-dry-flag
