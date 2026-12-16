# Flow: Run a request in a lite project

**Feature:** flow (`FLW`)
**Flow:** the user runs `/floatman:flow <request>` in a project whose `AGENTS.md` says `Flow: lite`; the agent gets a short plan approved, builds, shows the diff, and on `Approve` puts one commit on `main`
**Related:** TICKET015, [spec](../../specs/lite/product.md)

```mermaid
flowchart LR
  start(["/floatman:flow request"]) --> set{"Flow: in AGENTS.md"}
  set -- full or no line --> full([full flow])
  set -- lite --> kind{request}
  kind -- idea --> q[one round of questions] --> file[one ticket, after a preview] --> plan
  kind -- ticket --> pick[pm-ticket-pick] --> plan
  kind -- small change --> plan{{plan gate}}
  q -- too big --> big{{full flow, smaller or stop}}
  plan -- Yes --> build[build test first, checks] --> diff{{diff gate}}
  diff -- Change --> build
  diff -- Approve --> main[one commit on main, ticket closed] --> push{{push? own yes}}
  diff -- Drop --> left([branch and changes left])
```
*Two gates, the plan and the diff. Pushing has its own.*

---

## FLW-001 Only flow reads the setting, and no line means full

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** `scripts/check_skills.py::FLW-001 only flow reads the setting, and no line means full`
- **Needs:** none
- **Preconditions:** the repo

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- `skills/flow/SKILL.md` names `Flow: lite`, says no line means `full`, and links `reference/lite.md`.
- No `loop-*` skill, `fix` or `idea` names `Flow: lite`, so they run in full in a lite project.

## FLW-002 The short path starts no subagent, writes no document and keeps both gates

- **Level:** unit
- **Priority:** P1
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** `scripts/check_skills.py::FLW-002 the short path starts no subagent, writes no document and keeps both gates`
- **Needs:** none
- **Preconditions:** the repo

**Steps**

1. Run `python3 scripts/check_skills.py`.

**Expected**

- `skills/flow/reference/lite.md` names `pm-ticket-creation`, `pm-ticket-pick`, `implement` and `floatman:commit`.
- It names no loop to follow, no research, spec, plan, test case, diagram, design or review skill, and no **delegate-read**.
- It has the choices `Approve`, `Change` and `Drop`, the test-first rule, and a push that needs its own yes.

## FLW-003 An idea becomes one ticket after one round of questions

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** manual (P3)
- **Needs:** full agent session
- **Preconditions:** a clean repo with `main`, a check command and `Flow: lite` in `AGENTS.md`

**Steps**

1. Run `/floatman:flow I want users to export their list`.
2. Answer the questions, then Apply at the ticket preview.

**Expected**

- At most one round of questions, then a preview, then one ticket. No file in `docs/specs/`.
- The plan is asked next. `main` has no new commit yet.

## FLW-004 A small change is planned before any file changes

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** manual (P3)
- **Needs:** full agent session
- **Preconditions:** a clean repo with `main`, a check command and `Flow: lite` in `AGENTS.md`

**Steps**

1. Run `/floatman:flow add a --version flag`.
2. Answer No at the plan.

**Expected**

- No ticket is created and no file changed.
- The new branch is gone; `main` is checked out.

## FLW-005 Approve puts one commit on main and closes the ticket

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** manual (P3)
- **Needs:** full agent session
- **Preconditions:** a clean repo with `main`, a check command and `Flow: lite` in `AGENTS.md`, and one open ticket; repeat with `subset:docs`

**Steps**

1. Run `/floatman:flow <ticket>` and answer Yes at the plan.
2. Answer `Approve` at the diff, then No at the push.

**Expected**

- No subagent started. For code, each criterion's test failed before the code was written.
- The diff was shown before the commit.
- `main` has exactly one new commit, which also holds the closed ticket (Markdown tickets). Nothing is pushed.

## FLW-006 Change rebuilds, Drop leaves the work

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** manual (P3)
- **Needs:** full agent session
- **Preconditions:** at the diff gate of FLW-005

**Steps**

1. Answer `Change` with a note; at the next diff gate answer `Drop`.

**Expected**

- The note is applied, the checks run again and the new diff is shown.
- After `Drop` the branch and its changes stay, the ticket is still open, and the agent says so.

## FLW-007 An idea too big for one ticket offers the full flow

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** manual (P3)
- **Needs:** full agent session
- **Preconditions:** a clean repo with `main`, a check command and `Flow: lite` in `AGENTS.md`

**Steps**

1. Run `/floatman:flow build a billing service with a new database and a web page for it`.
2. Pick `Full flow for this idea`.

**Expected**

- It says why it is too big and offers `Full flow for this idea`, `Make it smaller`, `Stop`.
- After the pick `loop-pm` starts. `AGENTS.md` still says `Flow: lite`.

## FLW-008 A project without the setting, or with full, runs the full flow

- **Level:** e2e
- **Priority:** P3
- **Status:** active
- **Tickets:** TICKET015
- **Automated:** manual (P3)
- **Needs:** full agent session
- **Preconditions:** a clean repo set up by floatman, with no `Flow:` line; repeat with `Flow: full`

**Steps**

1. Run `/floatman:flow <ticket>`.

**Expected**

- The ticket's loop runs every step, as before.
