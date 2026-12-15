---
id: 73005fb
title: TICKET010 - skills: tests reviewer checks test cost
status: closed
labels: [type:feature, subset:engineering, story:qa-test-cost, skills]
created: 2026-12-14
---
As the person reviewing a round, I want the tests reviewer to flag tests that break the pyramid rules, so that cost is checked a third time.

Acceptance:
- Given a round whose test starts a service its case's `Needs:` does not name, When `eng-review` runs, Then the tests reviewer reports it.
- Given an e2e test outside a **Crucial flow**, or a new automated case without `Needs:`, When `eng-review` runs, Then the tests reviewer reports it.

Technical notes:
- Spec: [docs/specs/qa-test-cost/product.md](../specs/qa-test-cost/product.md) (requirement 8), QDR003.
- `eng-review/reference/criteria.md`, the `tests` row.
- Depends on: TICKET008 (9adf644).

## Comments

### 2026-12-15 claude
Landed on main in the squash commit "skills: tests reviewer checks test cost".
