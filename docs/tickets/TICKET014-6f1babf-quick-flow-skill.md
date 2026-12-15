---
id: 6f1babf
title: TICKET014 - skills: /quick-flow, small features in a few steps
status: closed
labels: [type:feature, subset:engineering, story:quick-flow, skills]
created: 2026-12-15
---
As a presenter teaching floatman, I want a /quick-flow that takes one small request from idea to a
commit on main in a few visible steps, so that I can demo the whole loop live, cheaply, even on a
free model.

Acceptance:
- Given a clean tree and a small request, When the user runs `/floatman:quick-flow <request>`, Then
  it creates `quick/<slug>` from up-to-date main and shows a short plan (what changes, which checks
  run) through `implement`, and changes no file before the user says Yes.
- Given the plan is approved, When the build and the repo's checks finish, Then it shows a short
  summary and the diff stat (a Plannotator review when installed, otherwise in the chat) and asks
  `Approve`, `Change`, `Drop`.
- Given `Approve`, Then it commits through `floatman:commit` with the request in the commit body,
  fast-forwards main, deletes the branch, and pushes only after a separate yes.
- Given `Change`, Then it applies the feedback and goes back to the build. Given `Drop`, Then it
  leaves the branch and its staged changes as they are and says so.
- Given a request too big for it (several components, needs a spec, a design or a new dependency),
  Then it stops before the plan and suggests `/floatman:flow <request>`.
- Given a dirty tree, Then it stops and shows it, never stashing. Given no request, Then it asks
  for one.
- Given any run, Then it creates no ticket, starts no subagents, and writes no research, spec, DR
  or diagram. It reads no SKILL.md besides `implement` and `commit`, and works without Plannotator
  or MCP (questions in the chat).
- Given the skill file, Then SKILL.md stays under ~400 words, is user-invoked only
  (`disable-model-invocation`, like /fix), and the repo's static checks and README skill list
  include it.

Technical notes:
- Modelled on `skills/fix` (branch, gate, fast-forward) and reuses `implement` for the plan gate,
  build, checks and commit.
- Related: personal-website needs a Workflow Map box and a skills page for /quick-flow when it next
  syncs skills. That's a separate ticket there.

Terms:
- **Quick flow**: the /quick-flow route: one small request, a plan gate and a diff gate, no ticket,
  no subagents. Avoid: lite flow, demo flow.

## Comments

### 2026-12-15 claude
Landed on main in the squash commit "skills: add /quick-flow for small features".
