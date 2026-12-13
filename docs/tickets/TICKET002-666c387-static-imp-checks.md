---
id: 666c387
title: TICKET002 - skills: check static IMP cases in a self-test
status: closed
labels: [type:test, subset:qa, story:skill-tests, skills]
created: 2026-12-13
---
As a floatman maintainer, I want the static implement cases checked by a script on every commit, so that a broken skill wiring fails pre-commit instead of waiting for someone to grep.

Acceptance:
- Given `scripts/check_skills.py`, When run with `--self-test`, Then it runs one check per case IMP-004, IMP-005, IMP-007 and IMP-008, each named after its case ID, and prints "self-test ok" when all pass.
- Given a domain word added to `skills/implement/SKILL.md` (or a loop that stops calling its `*-implement`, a removed `implement` row in `shared/harness.md`, a skill missing from README or CLAUDE.md), When the check runs, Then it fails and names the case ID.
- Given the `self-tests` pre-commit hook, When a `*.py` file changes, Then it runs `check_skills.py --self-test` too.
- Given `docs/qa/implement/build-a-plan.md`, When the cases are automated, Then IMP-004, 005, 007 and 008 have `Automated: scripts/check_skills.py::<case ID> <name>`.
- Given CLAUDE.md, Checks, Then it lists the new command.

Technical notes:
- Built through loop-qa (qa-test-cases, then qa-implement at the unit level). This is the first real run of qa-implement and IMP-006.
- Standard library only, like the other scripts. Each check proves it can fail (qa-test-build step 4).
- AGENTS.md `## Quality Assurance` unit row already names the self-tests; add the new script there.

## Comments

### 2026-12-13 claude
Landed on main in the squash commit "skills: check static IMP cases on every commit".
