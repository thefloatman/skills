# Quick flow: Run a request

**Feature:** quick-flow (`QFL`)
**Flow:** the user runs `/floatman:quick-flow <request>`; the agent branches, gets the plan approved through `implement`, builds, shows the diff, and on `Approve` commits and fast-forwards `main`
**Related:** TICKET014, [fix](../../../skills/fix/SKILL.md) (the model)

```mermaid
flowchart LR
  start([/floatman:quick-flow req]) --> pre{clean tree, request, small?}
  pre -- dirty --> dirty([stop, show status])
  pre -- too big --> big([stop, suggest /floatman:flow])
  pre -- ok --> br[quick/slug from main] --> plan{{plan gate: implement}}
  plan -- Yes --> build[build + checks] --> diff{{diff gate}}
  diff -- Approve --> commit[floatman:commit, ff main, delete branch] --> push{{push? own yes}}
  diff -- Change --> build
  diff -- Drop --> left([branch + staged changes left])
```

---

## QFL-001 The skill file is user-invoked, short and self-contained

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET014
- **Automated:** `scripts/check_skills.py::QFL-001 quick-flow is user-invoked, short and self-contained`
- **Needs:** none
- **Preconditions:** the repo

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- `skills/quick-flow/SKILL.md` has `disable-model-invocation: true`, under 400 words, names
  `implement` and `floatman:commit`, and starts no subagent (no **delegate-read**, no research or
  review skill).
- `README.md` and `CLAUDE.md` list `quick-flow`.

## QFL-002 A small request is planned before any file changes

- **Level:** e2e
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET014
- **Automated:** manual (a full agent session; an eval case like IMP-003 can follow)
- **Needs:** full agent session
- **Preconditions:** a clean repo with `main` and a check command

**Steps**

1. Run `/floatman:quick-flow add a --version flag`.
2. Answer No at the plan.

**Expected**

- Branch `quick/<slug>` exists from up-to-date `main`; the plan names the files and the checks.
- After No, no file changed.

## QFL-003 Approve commits, fast-forwards main and asks before push

- **Level:** e2e
- **Priority:** P2
- **Status:** active
- **Tickets:** TICKET014
- **Automated:** manual (a full agent session)
- **Needs:** full agent session
- **Preconditions:** QFL-002 with Yes at the plan

**Steps**

1. Answer `Approve` at the diff gate, then No at the push.

**Expected**

- One commit on `main` through `floatman:commit`, the request in its body, no merge commit.
- `quick/<slug>` is deleted; nothing pushed.

## QFL-004 Change rebuilds, Drop leaves the work

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET014
- **Automated:** manual (a full agent session)
- **Needs:** full agent session
- **Preconditions:** at the diff gate

**Steps**

1. Answer `Change` with a note; at the next diff gate answer `Drop`.

**Expected**

- The note is applied, the checks run again, and the diff gate is asked again.
- After `Drop`, the branch and its staged changes stay; the agent says so.

## QFL-005 A dirty tree, no request or a too-big request stops early

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET014
- **Automated:** manual (a full agent session)
- **Needs:** full agent session
- **Preconditions:** a repo

**Steps**

1. Run it with an uncommitted file; then with no request; then with "add a billing service with a
   new database".

**Expected**

- Dirty: it stops and shows `git status`, never stashes.
- No request: it asks for one.
- Too big: it stops before the plan and suggests `/floatman:flow <request>`.
