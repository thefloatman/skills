---
id: d1bcc30
title: TICKET001 - skills: add implement and domain implement skills
status: closed
labels: [type:refactor, subset:engineering, story:reusable-skills, skills]
created: 2026-12-12
---
As a floatman loop author, I want one domain-agnostic `implement` skill that domain skills (eng, design, qa, docs, pm) build on, so that every loop shares one build-check-commit contract and each domain adds only its own rules.

Acceptance:
- Given a ticket with an approved plan, When a domain skill runs `floatman:implement` with its build rule, Then implement builds exactly the plan with that rule, runs the repo's gates, records evidence per acceptance criterion and leaves one commit on the ticket branch through `floatman:commit`.
- Given `implement` is run with no build rule, When it builds, Then it checks each acceptance criterion by hand and records how.
- Given a plain request and no ticket, When `implement` runs, Then it shows a short plan (files, steps, checks) and asks yes before any edit, and on `main` it first creates a `<type>/<slug>` branch.
- Given the text of `skills/implement/SKILL.md`, When it is read, Then it names no domain, subset or domain skill.
- Given loop-engineering, When `eng-implement` runs, Then it runs `floatman:implement` with red-green-refactor and the test-level guides, and its Input and Leaves are unchanged, so eng-review works as before.
- Given loop-design, loop-docs, loop-qa and loop-pm, When they reach their stage-and-commit step, Then they call `design-implement`, `docs-implement`, `qa-implement` or `pm-implement` instead, and each of those runs `floatman:implement` with its own build rule.
- Given loop-qa calls `qa-implement`, When `qa-test-build` runs inside it, Then `qa-test-build` does not commit on its own (it still commits when run directly).
- Given a domain skill installed alone (`npx skills add ...@eng-implement`), When `floatman:implement` is missing, Then the fallback in `shared/harness.md` (Missing skills) applies.
- Given the change, When the checks run, Then `python3 scripts/sync_shared.py --check` and the five self-tests pass, every relative link resolves, and README and CLAUDE.md list `implement` and the five domain skills.

Technical notes:
- Calls go by name (`floatman:implement`), never by a link into another skill's folder (CLAUDE.md, Each skill installs alone).
- `implement` has no subset prefix, like `commit`. It stays model-invocable.
- `eng-implement` keeps `reference/test-levels/`; the rest of its steps move to `implement`.
- Touches: skills/implement (new), eng/design/qa/docs/pm-implement, loop-engineering, loop-design, loop-docs, loop-qa, loop-pm, qa-test-build, shared/harness.md, README.md, CLAUDE.md.
- INVEST: Small fails (one core skill, five domain skills, five loops). Kept as one ticket at the user's request.
- Plugin version bump goes in its own commit.

Terms:
- **Build rule**: the domain-specific way a domain implement skill tells `implement` to build (e.g. red-green-refactor for code). Avoid: strategy, mode
- **Domain implement skill**: `eng-implement`, `design-implement`, `qa-implement`, `docs-implement`, `pm-implement`; each runs `implement` with its build rule. Avoid: implement variant

## Comments

### 2026-12-12 claude
Landed on main in the squash commit "skills: add implement and domain implement skills".
