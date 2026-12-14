# QDR002: Own eval runner in Docker, free checks, any agent

**Status:** Accepted
**Date:** December 14, 2026
**Authors:** thefloatman, Claude
**Impacted Domain / Area:** skills, tests
**Related:** QDR001 (superseded by this), TICKET003, [skill-tests spec](../specs/skill-tests/product.md)

---

## Context

QDR001 runs the behaviour IMP cases with `claude plugin eval`. A full run costs about $1.90 on Opus,
grades from Claude Code's trace with a Claude judge, and runs no other agent. Floatman skills also
install into opencode and Codex, and the user wants a cheaper check that works with them.

```mermaid
flowchart LR
  cases[evals/*/case.yaml] --> cpe[claude plugin eval] --> trace[Claude trace + Claude judge]
```
*Today one agent runs the cases and the grade depends on that agent's trace.*

## Options

### Option A: Keep `claude plugin eval`, cheaper model
- Pros: no new code.
- Cons: still Claude only; graders still read Claude's trace.

### Option B: Our own runner on the host, each agent's own sandbox
- Pros: small; no Docker.
- Cons: opencode has no sandbox, so an unattended agent can touch the Mac; host shims (Xcode git,
  asdf) break runs, as seen in TICKET003.

### Option C: Our own runner, each case in a Docker container
- Pros: any agent with a headless command; same tools on every machine; nothing outside the
  container can be touched.
- Cons: Docker becomes a requirement for the evals; slower start per case.

### Option D: Tuist sandboxes (`@tuist/opencode-sandbox`)
- Pros: managed remote machines.
- Cons: opencode only; remote, so the local fixture repo is not mounted; needs a Tuist account;
  version 0.1.1.

### Option E: Mock the model (record and replay)
- Pros: free after the first run.
- Cons: a skill edit changes the request, so the recording no longer fits exactly when the check is
  needed (QDR001, Option C).

## Outcome

Option C, chosen by the user. `evals/run.py` runs Claude Code and opencode in Docker, on demand,
only for the cases whose skills changed since `main`. Grading is free: each case's `check.py`
reads the repo and the final message, no judge model. A free layer runs on every commit: text
checks on the skills, and fake agents that prove each `check.py` catches a bad run.

```mermaid
flowchart LR
  commit[every commit] --> text[check_skills.py text rules] & fake[fake agents vs check.py]
  demand[on demand] --> run[evals/run.py] --> ctr[Docker: claude -p / opencode run] --> chk[check.py]
```
*Free checks on every commit; real agents only on demand, graded without a model.*

## Consequences

- QDR001 is superseded; `case.yaml` files and the `claude plugin eval` commands go.
- Docker (or colima) is needed only to run the evals, never to use the skills.
- No judge: what the repo and the final message can't show stays manual (IMP-001's red-then-green
  order).
- Results differ by model; each result records the agent and model.
- Adding Codex later is one more agent entry in the runner.
