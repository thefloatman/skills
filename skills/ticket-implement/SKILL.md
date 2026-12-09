---
name: ticket-implement
description: Ticket workflow step 4 - implement the approved ticket plan and run the repo's checks, then commit the result on the ticket branch. Use when the user asks for floatman ticket-implement, or right after ticket-plan is approved. Do not use without an approved plan for the current ticket.
---

# Ticket implement

**Input:** ticket branch, plan approved by the user in this conversation.
**Leaves:** one new commit on the ticket branch, clean tree, checks passing, each acceptance criterion marked met or not met.

## Steps

1. No approved plan (in context, or `<scratchpad>/plan/TICKET<NNN>.md` that doc-review approved): stop
   and run ticket-plan.
2. Implement exactly the approved plan. Follow the repo's `AGENTS.md` / `CLAUDE.md` style rules.
   Add or update the tests the plan names. The code changes what a doc's diagram shows: run
   `floatman:doc-visuals` on that doc. Single writer: you edit the code yourself; never
   delegate edits to a subagent.
3. **Gates.** Run the repo's format, lint/type check and test commands for the changed components
   (see `AGENTS.md`, `Makefile`, `package.json`). Fix failures and run them again. All green before
   step 6.
4. The plan turns out wrong (missing file, wrong approach, scope change): stop. Say what is wrong
   and go back to ticket-plan with that reason. Do not improvise around it.
5. Repo has a `.logs/` session-log convention (in the floatman folder,
   [tickets.md, Floatman folder](../ticket-pick/reference/tickets.md#floatman-folder)): add the ticket ID and a one-line summary.
6. Commit on the ticket branch, so ticket-review sees only this round's changes. Never on `main`.
   - Stage only the files this round changed, plus the docs and design ticket-plan approved
     (never `git add -A` or `git add .`).
   - Message in a scratchpad file: title `<id>: <what this round did>`, max 50 chars, and a short
     body. These commits are squashed by ticket-ship, so keep them brief.
   - Run `floatman:commit` with that message: it adds the trailers and asks the user yes or no.
     Never ask the user to type `/floatman:commit`. `No`: stop, changes stay staged. Tell the user
     the next steps: say what to change (Claude fixes it and asks again), or run
     `/floatman:ticket-loop` later, which finds the ticket and resumes here.
7. Do not push or touch the ticket.

End with: commit hash, files changed, commands run with pass/fail, each acceptance criterion with evidence
(test name or command output).
