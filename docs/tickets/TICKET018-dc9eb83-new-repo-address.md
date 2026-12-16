---
id: dc9eb83
title: TICKET018 - skills: Use the new repo address thefloatman/skills
status: closed
labels: [type:chore, subset:engineering, story:native-install, skills]
created: 2026-12-16
---
As a developer installing the floatman skills, I want every install command and link to use the
repo's current address, so that I install from the right place.

Acceptance:
- Given the README, When I read an install command or repo link, Then it says `thefloatman/skills`.
- Given the shared files changed, When the sync script and the repo's checks run, Then every
  skill's copy matches and the checks pass.
- Given a search for `thefloatman/floatman-skills`, When it runs on the repo, Then only past
  tickets and shipped specs still match.
- Given the local clone, When I run `git remote -v`, Then it shows `thefloatman/skills` and a
  fetch works.

Technical notes:
- Edit `README.md`, `CLAUDE.md`, `shared/` and `skills/flow/SKILL.md`; make the copies with
  `scripts/sync_shared.py`.
- The plugin name `floatman`, the marketplace name and all skill names stay.

## Comments

### 2026-12-16 claude
Landed on main in the squash commit "skills: use the new repo address".
