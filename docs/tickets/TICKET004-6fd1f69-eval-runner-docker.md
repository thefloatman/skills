---
id: 6fd1f69
title: TICKET004 - skills: eval runner runs stop cases in Docker
status: open
labels: [type:feature, subset:engineering, story:skill-tests, skills]
created: 2026-12-14
---
As a floatman maintainer, I want `evals/run.py` to run behaviour cases with Claude Code in a Docker container and grade them with each case's `check.py`, so that I can check a skill change on demand, paying only for the cases it touched.

Acceptance:
- Given Docker is not running, When `evals/run.py` runs, Then it stops before any case with a one-line hint.
- Given a skill change since `main`, When `evals/run.py` runs, Then only the cases whose `skills:` name a changed skill run; `--all` runs every case.
- Given IMP-003 and IMP-010 ported to `prompt.md` + `scaffold.sh` + `check.py`, When Claude Code runs a skill edited to skip its question, Then both cases fail.
- Given a run, Then each result records agent, model and pass/fail, results are gitignored, and logins never enter the image.

Technical notes:
- Spec: [docs/specs/skill-tests/product.md](../specs/skill-tests/product.md), QDR002.
- Research how the floatman skills install inside the container for Claude Code (plugin dir). `--model` is passed to the agent. The old `claude plugin eval` cases stay until the port ticket removes them.

## Comments
