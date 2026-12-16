# Product Spec: Lite, a shorter flow a project can choose

**Ticket:** story `lite` (split with pm-ticket-split)
**Status:** Approved
**Date:** December 16, 2026
**Authors:** thefloatman, Claude
**Related:** `skills/flow/SKILL.md`, `skills/pm-init-project/SKILL.md`, `skills/pm-upgrade-project/SKILL.md`, [TICKET014](../../tickets/TICKET014-6f1babf-quick-flow-skill.md) (quick-flow, removed by this story)

---

## Problem

Every project set up with floatman gets the whole workflow map: a spec and a ticket split for each
idea, research subagents, an approved plan with its documents, AI review rounds. That is too much
for people with few tokens, and too long to show in a demo. `/quick-flow` covers one small request,
but it is a separate command: it does not make `/flow` lighter for the project.

## Users & Goals

- **Someone with few tokens:** uses `/flow` every day without paying for subagents and documents.
- **A presenter:** shows an idea becoming a commit on `main` in one sitting.
- **A team on the full flow:** sees no change.

## Scope

- In:
  - One setting in the project's `AGENTS.md`: `Flow: full` or `Flow: lite`.
  - `pm-init-project` asks for it; `pm-upgrade-project` checks it and can switch it.
  - `/flow` takes the short path when the setting is `lite`.
  - `/quick-flow` is removed once lite works.
- Out:
  - Any new skill. Lite uses the skills that exist.
  - Switches for single steps (a "custom" choice).
  - Changes to the full flow, the `loop-*` commands, `/fix` and `/idea`. They work the same in a
    lite project.
  - A smaller set of files in a lite project. Init creates the same files for both, so switching
    later moves nothing.

## User Flows

```mermaid
flowchart LR
  R["/flow request"] --> S{"Flow: in AGENTS.md"}
  S -->|full or no line| F[full flow, as today]
  S -->|lite| K{what is it}
  K -->|idea| Q[one round of questions] --> T[one ticket]
  K -->|ticket| P
  K -->|small change| P[short plan]
  T --> P
  P -->|you approve| B[build, run checks]
  B --> D{you review the diff}
  D -->|Change| B
  D -->|Approve| M[(commit on main)]
  D -->|Drop| X[branch kept as it is]
  Q -.->|too big for one ticket| O[offer the full flow for this idea]
```
*A lite project has one path with two approvals, the plan and the diff. Pushing is asked separately.*

**Choosing it**

1. Init asks `Full` or `Lite`, with one line on what each does, and writes the line.
2. Upgrade shows the current setting and asks whether it is still right. A project with no line
   counts as `full`; the offered fix adds the line.

**What each request does in a lite project**

| Request | Before the plan | Then |
|---|---|---|
| An idea | One round of questions, then one ticket filed after a preview | Short path |
| A ticket, any `subset:` | The ticket is picked | Short path |
| A small change | Nothing, no ticket | Short path |
| Something broken | - | `/fix`, as today |
| An idea for later | - | `/idea`, as today |

**What lite leaves out:** research subagents, specs, decision records, diagrams, test cases in
`docs/qa/`, AI code review, and the design review and accessibility audit of design tickets.

## Requirements

1. Only `flow` reads the setting. No line means `full`.
2. The short path: branch, short plan, approval, build, the repo's checks, diff review, commit,
   fast-forward `main`.
3. Code is built test first: a failing test for each criterion, then the code. Work without code
   (docs, design) is checked by hand against each criterion.
4. Lite starts no subagents and writes none of the documents listed above.
5. The plan and the diff each need the user's yes. `Approve` on the diff covers the commit, the
   fast-forward and closing the ticket. Push needs its own yes.
6. Lite reuses existing skills: `pm-ticket-creation` with a ready draft, `pm-ticket-pick`,
   `implement` with the approved plan and the test-first rule, and `commit`. A skill other than
   `flow`, `pm-init-project` and `pm-upgrade-project` is edited only when it cannot be used as it is.
7. An idea too big for one ticket (several components that ship separately, or a migration): flow
   says why and asks `Full flow for this idea`, `Make it smaller` or `Stop`. The setting does not change.
8. Removing quick-flow comes last. It covers the skill, its test cases and static check, and every
   mention in the README, `CLAUDE.md`, the glossary and `shared/harness.md`. TICKET014 stays as history.

## Acceptance Criteria

- Given a new project, when the user picks `Lite` in init, then `AGENTS.md` holds `Flow: lite` and
  the same files exist as for `Full`.
- Given a project with no `Flow:` line, when the user runs `/flow`, then it runs the full flow; when
  they run upgrade, then the missing line is reported and they can pick `Full` or `Lite`.
- Given a lite project, when the user gives `/flow` an idea, then they answer at most one round of
  questions, one ticket is filed, and no spec is written.
- Given a lite project, when the user gives `/flow` a small change, then no ticket is created and no
  file changes before the plan is approved.
- Given a lite project and a ticket of any `subset:`, when `/flow` runs it, then no subagent starts,
  and the diff is shown before anything is committed.
- Given the diff is shown, when the user picks `Approve`, then `main` has one new commit, the ticket
  (if any) is closed, and nothing is pushed without another yes.
- Given the diff is shown, when the user picks `Change`, then the note is applied, the checks run
  again and the new diff is shown; `Drop` leaves the branch and its changes as they are.
- Given a lite project, when the user runs `/loop-engineering` directly, then every full step runs.
- Given lite works, when quick-flow is removed, then the repo's checks pass and only history still
  mentions it: TICKET014, its `story:` label and this spec.

## Open Questions

None. How much lite saves has not been measured; the docs must not claim a number until it is.

## Terms

- **Lite**: added to `docs/GLOSSARY.md` with this spec. **Quick flow** leaves the glossary when the
  skill is removed.
