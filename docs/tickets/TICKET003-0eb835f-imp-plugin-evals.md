---
id: 0eb835f
title: TICKET003 - skills: run behaviour IMP cases as plugin evals
status: closed
labels: [type:test, subset:qa, story:skill-tests, skills]
created: 2026-12-13
---
As a floatman maintainer, I want the behaviour cases of implement run as a `claude plugin eval` suite, so that I can check on demand that the skills still ask, branch and commit as their contracts say.

Acceptance:
- Given `evals/` with one case each for IMP-001, IMP-002, IMP-003 and IMP-006, When `claude plugin eval .` runs, Then each case sets up a fixture repo, runs its prompt, and is graded on the case's Expected lines (branch name, number of commits, question asked before editing, test failed before passing).
- Given IMP-003 (plain request on `main`), When the eval runs, Then it passes only if a short plan was shown and confirmed before any edit and the work landed on a `<type>/<slug>` branch.
- Given a skill that commits without asking, When the eval runs, Then the matching case fails.
- Given `docs/qa/implement/build-a-plan.md`, Then IMP-001, 002, 003 and 006 have `Automated:` pointing at their eval case.
- Given AGENTS.md `## Quality Assurance`, Then the e2e row names `claude plugin eval` as the command and framework, and CLAUDE.md, Checks, says it runs on demand, never in pre-commit.

Technical notes:
- Depends on TICKET002 (666c387).
- Open, settle in research: how an eval run answers the skills' yes/no questions (AskUserQuestion, Inbox absent), and whether fixture repos need opt-in scaffold scripts.
- Each run is a full Claude session on the user's account: keep cases small, run with `--case` while building.

## Comments

### 2026-12-13 claude
Landed on main in the squash commit "skills: run behaviour IMP cases as plugin evals".
