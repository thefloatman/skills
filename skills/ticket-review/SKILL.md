---
name: ticket-review
description: Ticket workflow step 4 - have the user review the uncommitted ticket diff in Plannotator and decide whether to ship or go back to planning. Use for /floatman:ticket-review or after ticket-implement. Do not use for general code review or for diffs outside a git-bug ticket branch.
---

# Ticket review

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** ticket branch with uncommitted changes from ticket-implement.
**Leaves:** a verdict - `approved` (go to ticket-ship) or `changes requested` (go to ticket-plan).
Feedback is saved as a ticket comment. Code is not changed.

## Steps

1. No uncommitted changes: stop and say so.
2. Invoke the `plannotator-review` skill on the current worktree. Wait for the result.
3. Decide:
   - Approved, no annotations or requested changes: verdict `approved`.
   - Rejected, or any annotation or requested change: verdict `changes requested`.
   - Unclear: ask with AskUserQuestion, options "Approve" and "Request changes".
4. `changes requested`: as the Claude identity, add the feedback to the ticket with
   `GB bug comment new <id> -F <file> --non-interactive` (write the feedback to a scratchpad file
   first, quoted as the user gave it). Switch identity back. Then go to ticket-plan with that feedback.
   Do not fix the code directly.

End with the verdict and, for `changes requested`, the feedback list.
