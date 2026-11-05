---
name: ticket-implement
description: Ticket workflow step 3 - implement the approved ticket plan and run the repo's checks, without committing. Use for /floatman:ticket-implement or right after ticket-plan is approved. Do not use without an approved plan for the current git-bug ticket.
---

# Ticket implement

**Input:** ticket branch, plan approved by the user in this conversation.
**Leaves:** uncommitted changes, checks passing, each acceptance criterion marked met or not met.

## Steps

1. No approved plan in context: stop and run ticket-plan.
2. Implement exactly the approved plan. Follow the repo's `AGENTS.md` / `CLAUDE.md` style rules.
   Add or update the tests the plan names.
3. Run the repo's format, lint/type check and test commands for the changed components
   (see `AGENTS.md`, `Makefile`, `package.json`). Fix failures and run them again.
4. The plan turns out wrong (missing file, wrong approach, scope change): stop. Say what is wrong
   and go back to ticket-plan with that reason. Do not improvise around it.
5. Do not commit, stage, push or touch the ticket.
6. Repo has a `.logs/` session-log convention: add the ticket ID and a one-line summary.

End with: files changed, commands run with pass/fail, each acceptance criterion with evidence
(test name or command output).
