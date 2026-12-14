---
id: 933709e
title: TICKET006 - skills: port remaining IMP cases to the runner
status: closed
labels: [type:test, subset:qa, story:skill-tests, skills]
created: 2026-12-14
---
As a floatman maintainer, I want IMP-001, 002, 006 and 009 in the runner's format and the `claude plugin eval` setup removed, so that there is one set of cases.

Acceptance:
- Given `docs/qa/implement/build-a-plan.md`, Then each automated IMP e2e case points at its case folder, and no `case.yaml` is left in `evals/`.
- Given AGENTS.md and CLAUDE.md, Then the e2e row and Checks name `evals/run.py` and Docker, on demand, never in pre-commit.
- Given IMP-001, Then `check.py` checks that the commit includes a test; the red-then-green order is noted as manual.

Technical notes:
- Spec: [docs/specs/skill-tests/product.md](../specs/skill-tests/product.md), QDR002.
- Depends on: TICKET004 (6fd1f69).

## Comments

### 2026-12-14 claude
Live runs: IMP-001, 002 and 003 pass on opencode's free model. IMP-006 and IMP-009 are not yet run live: the user skipped the Claude runs and opencode's free limit was reached. IMP-009's plan-before-edit order was marked manual after the cases were approved (QDR002).

### 2026-12-14 claude
Landed on main in the squash commit "skills: port remaining IMP cases to the runner".
