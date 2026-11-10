---
name: ticket-plan
description: Ticket workflow step 2 - write an implementation plan for the current git-bug ticket and get it approved in Plannotator via ExitPlanMode. Use for /floatman:ticket-plan, after ticket-pick, or when ticket-review or ticket-implement sends work back to planning. Do not use for planning that is not tied to a git-bug ticket branch.
---

# Ticket plan

Commands: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** on a ticket branch with an `in-progress` ticket (ID is in the branch name).
Optional: review feedback or a reason the last plan failed.
**Leaves:** an approved plan in the conversation. No code changes.

## Steps

1. Get the ticket ID from the branch. Re-read the ticket and its comments if not in context.
   Ticket has the `design` label and its `product.md` has no `**Design:**` link: run `floatman:design-ticket` first.
2. Call `EnterPlanMode`. Explore read-only. Do not edit any file except the plan file.
3. Write the plan with these sections:
   - Goal (ticket ID + title)
   - Acceptance criteria. Missing or unclear: ask the user with AskUserQuestion. Never guess scope.
   - Files to change
   - Approach
   - Tests
   - Risks
   - Out of scope
   - If this is a revision: "Feedback addressed", one line per earlier comment or annotation.
4. Call `ExitPlanMode`. Plannotator opens it for the user.
5. Feedback comes back (plan denied): revise to address every annotation, then call `ExitPlanMode` again.
   Never resubmit an unchanged plan.
6. Approved: stop. Write no code in this skill.
