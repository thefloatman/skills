---
id: 6fd1f69
title: TICKET004 - skills: eval runner runs stop cases in Docker
status: closed
labels: [type:feature, subset:engineering, story:skill-tests, skills]
created: 2026-12-14
---
As a floatman maintainer, I want `evals/run.py` to run behaviour cases with Claude Code in a Docker container and grade them with each case's `check.py`, so that I can check a skill change on demand, paying only for the cases it touched.

Acceptance:
- Given Docker is not running, When `evals/run.py` runs, Then it stops before any case with a one-line hint.
- Given a skill change since `main`, When `evals/run.py` runs, Then only the cases whose `skills:` name a changed skill run; `--all` runs every case.
- Given IMP-003 and IMP-010 ported to `prompt.md` + `scaffold.sh` + `check.py`, When a fake agent skips the question (`evals/<case>/fake/bad-*.sh`), Then both cases fail; the first real Claude Code run waits for a login.
- Given a run, Then each result records agent, model and pass/fail, results are gitignored, and logins never enter the image.

Technical notes:
- Spec: [docs/specs/skill-tests/product.md](../specs/skill-tests/product.md), QDR002.
- Research how the floatman skills install inside the container for Claude Code (plugin dir). `--model` is passed to the agent. The old `claude plugin eval` cases stay until the port ticket removes them.

## Comments

### 2026-12-14 claude
Criterion 3 changed by the user: proven with fake agents (pulled forward from TICKET007) instead of a real Claude Code run, so no Claude login reaches the runner yet. The runner's real path was smoke-tested in Docker with an invalid key (agent error reported, check.py ran).

### 2026-12-14 claude
Landed on main in the squash commit "skills: eval runner runs stop cases in Docker".
