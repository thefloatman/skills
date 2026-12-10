---
name: eng-implement
description: Ticket workflow step 4 - implement the approved ticket plan test first (red, green, refactor per acceptance criterion) and run the repo's checks, then commit the result on the ticket branch. Use when the user asks for floatman eng-implement, or right after pm-ticket-plan is approved. Do not use without an approved plan for the current ticket.
---

# Ticket implement

**Input:** ticket branch, plan approved by the user in this conversation.
**Leaves:** one new commit on the ticket branch, clean tree, checks passing, each acceptance criterion marked met or not met.

## Steps

1. No approved plan (in context, or `<scratchpad>/plan/TICKET<NNN>.md` that docs-review approved): stop
   and run pm-ticket-plan.
2. Implement exactly the approved plan, test first. Follow the repo's `AGENTS.md` / `CLAUDE.md`
   style rules. For each `pending` case ID in the plan's Tests section, in the style of its level's
   guide ([unit](../qa-test-build/reference/unit.md), [integration](../qa-test-build/reference/integration.md),
   [e2e](../qa-test-build/reference/e2e.md)):
   - Red: write the test from the case's Steps and Expected, named `<case ID> <what it checks>`,
     run it, and check it fails for the expected reason (not a typo or import error).
   - Green: write the least code that makes it pass.
   - Refactor: tidy up with the tests still green.
     (Red-green loop inspired by Matt Pocock's `tdd` skill, https://github.com/mattpocock/skills, MIT.)
   - Set the case's `Automated:` in its flow file to `<test file>::<test name>`.
   A `manual` case: check it by hand and note how. The code changes what a doc's diagram shows: run
   `floatman:docs-visuals` on that doc. Single writer: you edit the code yourself; never
   delegate edits to a subagent.
3. **Gates.** Run the repo's format, lint/type check and test commands for the changed components
   (see `AGENTS.md`, `Makefile`, `package.json`). Fix failures and run them again. All green before
   step 6.
4. The plan turns out wrong (missing file, wrong approach, scope change): stop. Say what is wrong
   and go back to pm-ticket-plan with that reason. Do not improvise around it.
5. Repo has a `.logs/` session-log convention (in the floatman folder,
   [tickets.md, Floatman folder](../pm-ticket-pick/reference/tickets.md#floatman-folder)): add the ticket ID and a one-line summary.
6. Commit on the ticket branch, so eng-review sees only this round's changes. Never on `main`.
   - Stage only the files this round changed, plus the docs and design pm-ticket-plan approved
     (never `git add -A` or `git add .`).
   - Message in a scratchpad file: title `<id>: <what this round did>`, max 50 chars, and a short
     body. These commits are squashed by eng-ship, so keep them brief.
   - Run `floatman:commit` with that message: it adds the trailers and asks the user yes or no.
     Never ask the user to type `/floatman:commit`. `No`: stop, changes stay staged. Tell the user
     the next steps: say what to change (Claude fixes it and asks again), or run
     `/floatman:loop-engineering` later, which finds the ticket and resumes here.
7. Do not push or touch the ticket.

End with: commit hash, files changed, commands run with pass/fail, each acceptance criterion with evidence
(test name or command output).
