---
id: d9d03ec
title: TICKET005 - skills: run evals with opencode
status: open
labels: [type:feature, subset:engineering, story:skill-tests, skills]
created: 2026-12-14
---
As a contributor without a Claude subscription, I want the eval runner to run cases with opencode, so that I can check the skills with any model provider.

Acceptance:
- Given no Claude login, When `evals/run.py --agent opencode` runs, Then the cases run and pass with opencode alone.
- Given IMP-003 and IMP-010, When opencode runs a skill edited to skip its question, Then both cases fail.
- Given an agent with no login, Then it is skipped with one line; `--agent` naming it is an error.

Technical notes:
- Spec: [docs/specs/skill-tests/product.md](../specs/skill-tests/product.md), QDR002.
- Depends on: TICKET004 (6fd1f69).
- Research how opencode loads the skills, and its non-interactive permission setting.

## Comments
