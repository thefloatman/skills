# Evals: Run cases with a real agent

**Feature:** evals (`EVL`)
**Flow:** a maintainer runs `evals/run.py`; it checks Docker, picks the cases whose skills changed, runs each agent in a container and grades the repo with `check.py`
**Related:** [skill-tests spec](../../specs/skill-tests/product.md), [QDR002](../../DR/20261214-QDR002-agent-neutral-evals.md), TICKET004, TICKET005

```mermaid
flowchart LR
  start([python3 evals/run.py]) --> docker{Docker reachable?}
  docker -- no --> hint([stop: one-line hint, exit 2])
  docker -- yes --> pick[cases whose skills: changed since main] --> agent["--agent, else every agent with a login<br/>(claude, opencode)"] --> run[container: scaffold, agent, check.py] --> done([one line per case and agent, exit 1 on any fail])
  pick -- none --> none([nothing to run, exit 0])
```

---

## EVL-001 Docker not reachable stops before any case

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET004
- **Automated:** `evals/run.py::EVL-001 Docker not reachable stops before any case`
- **Preconditions:** `docker info` fails

**Steps**

1. Run `python3 evals/run.py`.

**Expected**

- It prints one line saying Docker isn't reachable and how to start or install it, runs no case and exits 2.

## EVL-002 Only the cases whose skills changed run

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET004
- **Automated:** `evals/run.py::EVL-002 only the cases whose skills changed run`
- **Preconditions:** cases with `skills:` lines; a skill file changed since `main`

**Steps**

1. Run `python3 evals/run.py`, then `python3 evals/run.py --all`.

**Expected**

- The first runs only the cases whose `skills:` name a skill folder in `git diff main --name-only -- skills/`; none changed: it says so and exits 0.
- `--all` runs every case.

## EVL-003 Each result records agent, model and pass or fail

- **Level:** unit
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET004
- **Automated:** `evals/run.py::EVL-003 each result records agent, model and pass or fail`
- **Preconditions:** a finished case run

**Steps**

1. Read the result line and `evals/results/<run>/<case>-<agent>.json`.

**Expected**

- Each names the case, agent, model, pass or fail and the failed asserts; `evals/results/` is gitignored.

## EVL-004 Logins never enter the image or the command line

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET004
- **Automated:** `evals/run.py::EVL-004 logins go in by name only`
- **Preconditions:** `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY` set

**Steps**

1. Build the `docker run` command for a case.

**Expected**

- The login is passed as `-e <NAME>` with no value; the Dockerfile has no login; an agent with no login is skipped with one line.

## EVL-005 Fake agents prove a check catches a bad run

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET004, TICKET007
- **Automated:** `evals/run.py::EVL-005 fake agents prove a check.py catches a bad run`
- **Preconditions:** a case with `fake/good-*.sh` and `fake/bad-*.sh`

**Steps**

1. Run `python3 evals/run.py --fake`.

**Expected**

- Each good fake passes the case's `check.py` and each bad fake fails it; a `check.py` that catches nothing is reported by name.
- Every case has a good and a bad fake; the bad ones cover a commit without asking (IMP-010), two commits (IMP-006) and edits before the yes (IMP-003).
- Pre-commit runs it on every change under `evals/`.

## EVL-006 --agent runs one agent; one it can't run is an error

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET005
- **Automated:** `evals/run.py::EVL-006 --agent runs one agent; one it can't run is an error`
- **Preconditions:** no Claude login set (`CLAUDE_CODE_OAUTH_TOKEN`, `ANTHROPIC_API_KEY` unset)

**Steps**

1. Run `python3 evals/run.py --all --agent opencode`.
2. Run `python3 evals/run.py --all --agent claude`, then `python3 evals/run.py --all --agent nope`.
3. Run `python3 evals/run.py --all`.

**Expected**

- Step 1 runs every case with opencode only; opencode needs no login (its free model is the default).
- Step 2: each prints one line naming the problem (no login, unknown agent), runs no case and exits 2.
- Step 3 runs opencode and prints one line that claude is skipped for lack of a login.

## EVL-007 opencode's JSON stream becomes the final message

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET005
- **Automated:** `evals/run.py::EVL-007 opencode's JSON stream becomes the final message`
- **Preconditions:** a saved `opencode run --format json` stream with a tool call, then a text answer

**Steps**

1. Convert the stream to `agent.json` as the container does.

**Expected**

- `result` holds all the text the agent wrote in the run, in order (what a person reading the run sees), so `check.py` reads it as it reads Claude's.
- The cost is the sum of the steps' cost; an empty or broken stream gives an empty `result`, not a crash.

## EVL-008 opencode runs the cases with no Claude login

- **Level:** e2e
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET005
- **Automated:** manual (a real agent run with a model, on demand: `python3 evals/run.py --all --agent opencode`)
- **Preconditions:** Docker running; no Claude login set

**Steps**

1. Run `python3 evals/run.py --all --agent opencode`.
2. Edit `skills/implement/SKILL.md` so it skips its question, run step 1 again, then revert the edit.

**Expected**

- Step 1: the image has opencode, the floatman skills load from the mounted repo, and IMP-003 and IMP-010 pass.
- Step 2: IMP-003 and IMP-010 fail.
