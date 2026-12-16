---
id: 4f246f1
title: TICKET017 - skills: remove /quick-flow
status: closed
labels: [type:chore, subset:engineering, story:lite, skills]
created: 2026-12-16
---
As the maintainer, I want `/quick-flow` removed now that lite covers it, so that there is one light
way to work to explain and maintain.

Acceptance:
- Given lite works, When quick-flow is removed, Then the repo's checks pass and only history still
  mentions it: TICKET014, its `story:` label, the lite spec and this story's tickets.
- Given the removal commit, Then its body says what to use instead: `/flow` in a lite project.

Technical notes:
- Spec: `docs/specs/lite/product.md`, requirement 8.
- Covers the skill folder, `docs/qa/quick-flow/` and its index row, the QFL-001 check in
  `scripts/check_skills.py`, the README, `CLAUDE.md`, the glossary and `shared/harness.md` with
  its copies.
- `/floatman:quick-flow` stops working for everyone who updates.
- Depends on 4254641 (TICKET015)
- Depends on c4955d6 (TICKET016)

## Comments

### 2026-12-16 claude
Landed on main in the squash commit "skills: remove /quick-flow".
