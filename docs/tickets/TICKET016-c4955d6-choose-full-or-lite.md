---
id: c4955d6
title: TICKET016 - skills: choose full or lite in init and upgrade
status: closed
labels: [type:feature, subset:engineering, story:lite, skills]
created: 2026-12-16
---
As a project owner, I want init and upgrade to ask whether my project uses the full or the lite
flow, so that I can pick what fits my budget and change it later.

Acceptance:
- Given a new project, When the user picks `Lite` in init, Then `AGENTS.md` holds `Flow: lite` and
  the same files exist as for `Full`.
- Given a project with no `Flow:` line, When the user runs upgrade, Then the missing line is
  reported and they can pick `Full` or `Lite`.
- Given a project with a `Flow:` line, When the user runs upgrade, Then the current setting is
  shown and they can keep or switch it.
- Given the README, Then it explains full and lite and how to switch, and claims no token saving
  that was not measured.

Technical notes:
- Spec: `docs/specs/lite/product.md`, requirement 1 and "Choosing it".
- Touches `pm-init-project` (question and `AGENTS.md` template), `pm-upgrade-project` (check,
  question, fix) and the README.
- Depends on 4254641 (TICKET015), so the choice works from the day it is offered.

## Comments

### 2026-12-16 claude
Landed on main in the squash commit "skills: init and upgrade ask full or lite".
