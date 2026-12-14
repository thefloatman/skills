---
id: c740e2c
title: TICKET007 - skills: free eval checks on every commit
status: closed
labels: [type:test, subset:qa, story:skill-tests, skills]
created: 2026-12-14
---
As anyone committing, I want fake agents and more skill text checks in pre-commit, so that a broken check or a deleted skill rule is caught for free.

Acceptance:
- Given each case's `check.py`, When the fake agents run in pre-commit, Then the good script passes and every bad script (commits without asking, commits twice, edits before the yes) fails.
- Given `scripts/check_skills.py`, Then it also checks: implement asks before `git switch`; every `floatman:commit` call follows an ask; no skill says `git add -A`. Each check can fail.

Technical notes:
- Spec: [docs/specs/skill-tests/product.md](../specs/skill-tests/product.md), QDR002.
- Depends on: TICKET006 (933709e).

## Comments

### 2026-12-14 claude
TICKET004 added `evals/run.py --fake`, the `eval-fakes` pre-commit hook and fake agents for IMP-003 and IMP-010. This ticket adds them for the other cases, plus the text checks.

### 2026-12-14 claude
Landed on main in the squash commit "skills: free eval checks on every commit".
