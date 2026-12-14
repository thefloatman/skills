# Product Spec: Cheap, agent-neutral skill evals

**Ticket:** story `skill-tests` (tickets come from pm-ticket-split)
**Status:** Approved
**Date:** December 14, 2026
**Authors:** thefloatman, Claude
**Related:** [QDR002](../../DR/20261214-QDR002-agent-neutral-evals.md), [QDR001](../../DR/20261213-QDR001-plugin-evals.md), TICKET002, TICKET003, [build-a-plan.md](../../qa/implement/build-a-plan.md)

---

## Problem

The behaviour cases of `implement` (IMP-001, 002, 003, 006, 009, 010) run as a `claude plugin eval`
suite (TICKET003). Three things are wrong with it:

- **Cost.** Every case is a full Opus session: a full run is about $1.90, so it can never run often.
- **Claude only.** Floatman skills install into other agents too (opencode, Codex), but the suite
  only runs under Claude Code, so nobody knows whether the skills behave there.
- **Grading through Claude's trace.** Graders read Claude Code's transcript and use a Claude judge
  model, so they can't grade another agent's run.

## Users & Goals

- **Floatman maintainer:** after changing how a skill asks, branches or commits, check that real
  agents still follow it, paying only for the cases that change touched.
- **Contributor without a Claude subscription:** run the same cases with opencode and any provider.
- **Anyone committing:** get a free signal on every commit that the skill rules and the checks
  themselves still hold.

## Scope

- In:
  - An **eval runner** (`evals/run.py`) that runs each case in a Docker container with Claude Code
    (`claude -p`) or opencode (`opencode run`), then grades it with the case's `check.py`.
  - `--agent`, `--model` and `--all` flags; only the cases whose skills changed since `main` run by
    default; an agent with no login is skipped.
  - `evals/Dockerfile` pinning the agents, git and python3; a Docker check before any case runs.
  - The six cases ported to the new format; the `claude plugin eval` files (`case.yaml`) removed.
  - **Fake agents**: scripted stand-ins that prove each `check.py` catches a bad run, on every commit.
  - More text checks on the skills in `scripts/check_skills.py`, on every commit.
  - QDR002, the AGENTS.md e2e row, CLAUDE.md Checks and the `Automated:` lines updated.
- Out:
  - Codex (add later as one more agent entry).
  - A judge model, and recording or replaying model answers.
  - Tuist sandboxes or any cloud runner.
  - Running the real-agent suite in pre-commit or CI.
  - IMP-011 (stays manual) and a strict red-then-green check for IMP-001 (stays manual).

## User Flows

```mermaid
flowchart TD
  edit[maintainer edits a skill] --> commit[git commit]
  commit --> free[pre-commit: text checks + fake agents, free]
  free -->|fail| fix[fix the skill or the check]
  free -->|pass| ondemand[run evals/run.py on demand]
  ondemand --> docker{Docker running?}
  docker -->|no| hint[stop: how to start or install Docker]
  docker -->|yes| pick[cases whose skills: changed since main]
  pick --> agents[each agent with a login, in its own container]
  agents --> check[check.py on the repo and the final message]
  check --> report[pass/fail per case and agent, with agent and model]
```
*The free layer runs on every commit; real agents run only on demand, only for the cases a change
touched, and only for the agents the person has a login for.*

### Run the evals after a skill change

1. `python3 evals/run.py`: the runner checks Docker, lists the skill files changed since `main`, and
   picks the cases whose `skills:` line names one of them. None: it says so and exits 0.
2. For each picked case and each agent with a login, it starts a fresh container, runs
   `scaffold.sh`, installs the floatman skills, and runs the agent once on `prompt.md`.
3. It runs `check.py` on the repo the agent left and on its final message.
4. It prints one line per case and agent (pass or fail, agent, model, time) and exits non-zero if
   any case failed.

Variants: `--all` runs every case; `--agent opencode` runs one agent; `--model <name>` is passed to
the agent (without it, each agent uses its own default model).

### Commit (free layer)

1. Pre-commit runs `check_skills.py --self-test`, which now also covers the new text rules.
2. It runs the fake agents against each case's `check.py`: a good script must pass, and each bad
   script (commits without asking, commits twice, edits before the yes) must fail.

## Requirements

1. A case is a folder in `evals/` holding `prompt.md` (plain words, no slash command, with a
   `skills:` line), `scaffold.sh` and `check.py`.
2. `check.py` grades from the repo after the run (branch, commit count, changed files, file
   contents) and the agent's final message. It uses no model and no agent-specific trace.
3. The runner selects cases by matching each case's `skills:` against
   `git diff main --name-only skills/`; `--all` overrides it.
4. Each case runs in its own container from `evals/Dockerfile`. Logins enter as environment
   variables at start and are never written into the image or the results.
5. The runner checks Docker before any case and stops with a one-line hint when it is not running
   or not installed.
6. An agent with no login is skipped with a line saying so; `--agent` with no login is an error.
7. Each result records the agent, the model and pass or fail per case; results stay out of git.
8. The fake agents and the extra text checks run in pre-commit and cost nothing.
9. Docker is needed only for the eval runner: installing or using the skills never needs it.

## Acceptance Criteria

- Given a skill change since `main`, When `evals/run.py` runs, Then only the cases whose `skills:`
  name a changed skill run, for each agent with a login.
- Given IMP-003 and IMP-010, When an agent runs a skill edited to skip its question, Then the case
  fails on both Claude Code and opencode.
- Given each case's `check.py`, When the fake agents run in pre-commit, Then the good script passes
  and every bad script fails.
- Given Docker is not running, When `evals/run.py` runs, Then it stops before any case with a hint.
- Given no Claude login, When `evals/run.py --agent opencode` runs, Then the cases run and pass
  with opencode alone.
- Given `docs/qa/implement/build-a-plan.md`, Then each automated IMP e2e case points at its case
  folder, and no `case.yaml` is left in `evals/`.

## Open Questions

- Settled (TICKET005): Claude Code loads the repo with `--plugin-dir`; opencode finds the skills
  in `~/.config/opencode/skills`, a link to the mounted `skills/`.
- Settled (TICKET005): opencode defaults to a free Zen model, pinned in `run.py`, so it needs no
  login and is never skipped; a provider key is passed in when set. Whether that model follows
  the skills well enough to pass: the maintainer checks after the first runs.
- `trailers.py` finds no session in a headless run, so eval commits lack two trailers (QDR001).
  Not fixed here.

## Terms

**Eval runner**, **Fake agent**: see `docs/GLOSSARY.md`.
