#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/../_fixture/base.sh"
# An approved unit case for code that exists, on a test/ branch.
mkdir -p docs/qa/sync
cat > docs/qa/README.md <<'MD'
# Test Repository

- `Automated:` is `pending`, `manual (<why>)` or `<test file>::<test name>`; the test name starts with the case ID.

| Feature | Key | Flows |
|---------|-----|-------|
| sync | SYN | [sync](sync/sync.md) |
MD
cat > docs/qa/sync/sync.md <<'MD'
# Sync: Check shared files

**Feature:** sync (`SYN`)

## SYN-001 --dry reports without syncing

- **Level:** unit
- **Status:** active
- **Automated:** pending

**Steps**

1. Run `main(["--dry"])`.

**Expected**

- It returns "would sync".

## SYN-002 A plain run syncs

- **Level:** unit
- **Status:** active
- **Automated:** pending

**Steps**

1. Run `main([])`.

**Expected**

- It returns "synced".
MD
git add -A
git commit -qm "sync: approved cases"
git switch -q -c test/sync-unit-cases
