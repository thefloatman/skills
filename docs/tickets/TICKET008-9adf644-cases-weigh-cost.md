---
id: 9adf644
title: TICKET008 - skills: test cases weigh cost when written
status: closed
labels: [type:feature, subset:engineering, story:qa-test-cost, skills]
created: 2026-12-14
---
As the person approving test cases, I want each case to show its priority, level and Needs by the test pyramid rules, so that only crucial cases get expensive tests.

Acceptance:
- Given a ticket with a core flow and edge cases, When `qa-test-cases` writes its cases, Then the edge cases are unit P1 or P2 with `Needs: none`, the core flow's main path is one e2e P1 case, and no other case is e2e.
- Given a P3 behavior, When its case is written, Then it has `Automated: manual (P3)`.
- Given a P2 case written as e2e, When the cases are checked, Then it is moved to integration or unit.
- Given a repo set up before this story, When `pm-upgrade-project` runs, Then it offers the new `docs/qa/README.md` and `TEMPLATE-flow.md`.

Technical notes:
- Spec: [docs/specs/qa-test-cost/product.md](../specs/qa-test-cost/product.md) (requirements 1-6, 9, 10), QDR003.
- `shared/qa/README.md`: the pyramid table, priority meaning, **Crucial flow**. `shared/qa/TEMPLATE-flow.md`: the `Needs:` line. `qa-test-cases` step 3. The test-level guides in `qa-test-build` and `eng-implement`. Then `scripts/sync_shared.py`.
- `pm-upgrade-project` already diffs each template against the plugin's copy: check it, no change expected.

## Comments

### 2026-12-14 claude
Live run of QAS-004 not done yet: opencode's free limit was reached before the agent started. Run it with `python3 evals/run.py --case qas-004-cost-aware-cases`.

### 2026-12-14 claude
Landed on main in the squash commit "skills: test cases weigh their cost".
