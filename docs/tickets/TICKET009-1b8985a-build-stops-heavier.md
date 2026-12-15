---
id: 1b8985a
title: TICKET009 - skills: building stops when a test is heavier than planned
status: closed
labels: [type:feature, subset:engineering, story:qa-test-cost, skills]
created: 2026-12-14
---
As the person running the tests, I want `qa-test-build` to stop when a test needs more than its case's Needs, so that heavy dependencies never slip in unasked.

Acceptance:
- Given a case with `Needs: none`, When `qa-test-build` finds the test needs a database, Then it stops and asks: move it down a level (saying what that takes), keep it and update `Needs:`, or leave it `manual`.

Technical notes:
- Spec: [docs/specs/qa-test-cost/product.md](../specs/qa-test-cost/product.md) (requirement 7), QDR003.
- Depends on: TICKET008 (9adf644).

## Comments

### 2026-12-15 claude
Landed on main in the squash commit "skills: building stops when a test is heavier".
