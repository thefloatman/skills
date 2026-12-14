# Evals: Run cases with a real agent

**Feature:** evals (`EVL`)
**Flow:** a maintainer runs `evals/run.py`; it checks Docker, picks the cases whose skills changed, runs each agent in a container and grades the repo with `check.py`
**Related:** [skill-tests spec](../../specs/skill-tests/product.md), [QDR002](../../DR/20261214-QDR002-agent-neutral-evals.md), TICKET004

```mermaid
flowchart LR
  start([python3 evals/run.py]) --> docker{Docker reachable?}
  docker -- no --> hint([stop: one-line hint, exit 2])
  docker -- yes --> pick[cases whose skills: changed since main] --> agent[agents with a login] --> run[container: scaffold, agent, check.py] --> done([one line per case and agent, exit 1 on any fail])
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
- **Tickets:** TICKET004
- **Automated:** `evals/run.py::EVL-005 fake agents prove a check.py catches a bad run`
- **Preconditions:** a case with `fake/good-*.sh` and `fake/bad-*.sh`

**Steps**

1. Run `python3 evals/run.py --fake`.

**Expected**

- Each good fake passes the case's `check.py` and each bad fake fails it; a `check.py` that catches nothing is reported by name.
