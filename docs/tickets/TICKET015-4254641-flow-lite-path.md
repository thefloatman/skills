---
id: 4254641
title: TICKET015 - skills: /flow takes the short path in a lite project
status: closed
labels: [type:feature, subset:engineering, story:lite, skills]
created: 2026-12-16
---
As someone with few tokens, I want `/flow` to take a short path when my project is set to lite, so
that I get from an idea to a commit on main without paying for subagents and documents.

Acceptance:
- Given `AGENTS.md` has no `Flow:` line or has `Flow: full`, When the user runs `/flow`, Then it
  runs the full flow as before.
- Given `Flow: lite` and an idea, When the user runs `/flow`, Then they answer at most one round of
  questions, one ticket is filed after a preview, and no spec is written.
- Given `Flow: lite` and a small change, Then no ticket is created and no file changes before the
  plan is approved.
- Given `Flow: lite` and a ticket of any `subset:`, Then no subagent starts, code is built test
  first, and the diff is shown before anything is committed.
- Given the diff is shown, When the user picks `Approve`, Then main has one new commit, the ticket
  (if any) is closed, and nothing is pushed without another yes.
- Given the diff is shown, When the user picks `Change`, Then the note is applied, the checks run
  again and the new diff is shown. `Drop` leaves the branch and its changes as they are.
- Given `Flow: lite` and an idea too big for one ticket, Then flow says why and asks `Full flow for
  this idea`, `Make it smaller` or `Stop`, and the setting does not change.
- Given `Flow: lite`, When the user runs `/loop-engineering` directly, Then every full step runs.

Technical notes:
- Spec: `docs/specs/lite/product.md`, requirements 1-7.
- No new skill. The change sits in `skills/flow`; another skill is edited only when it cannot be
  used as it is. The gate and merge steps of `skills/quick-flow` can move here.
- Related: 6f1babf (TICKET014)

## Comments

### 2026-12-16 claude
Landed on main in the squash commit "skills: /flow takes a short path in lite".
