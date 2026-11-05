---
name: ticket-ship
description: Ticket workflow step 5 - commit an approved git-bug ticket, merge it to main with --no-ff, close the ticket and push, each only after the user says yes. Use for /floatman:ticket-ship or after ticket-review approves. Do not use for a normal "commit this" request outside the ticket workflow - use /floatman:audit-commit for that.
---

# Ticket ship

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** ticket branch, uncommitted changes approved by ticket-review.
**Leaves:** on full ship - merged to `main` (checked out), ticket closed without `in-progress`, git-bug pushed.
On "Commit only" - commit on the ticket branch, ticket still `in-progress`.

Never commit, merge, close or push without the user's explicit yes. Never run `git commit` yourself:
commits go through `/floatman:audit-commit`, which only the user can start.

## Steps

1. Show the proposed commit message (title max 50 chars, body says what and why, references the
   ticket ID) and `git diff --stat`.
2. Ask with AskUserQuestion: "Commit + merge", "Commit only", "Edit message", "Stop".
   - Edit message: ask what to change, show it again, ask again.
   - Stop: leave everything as is.
3. Commit: stage only the files the ticket changed (never `git add -A` or `git add .`). Ask the user
   to run `/floatman:audit-commit` with the proposed message. Wait until `git log -1` shows the commit.
   "Commit only": stop here.
4. Merge: `git switch main && git pull --ff-only`, then `git merge --no-ff --no-commit <branch>`.
   - Conflicts: stop. Show `git diff --name-only --diff-filter=U` and ask the user how to proceed.
     Do not resolve or abort on your own.
   - Clean: propose `Merge <branch> (<ticket-id>)` as the message and ask the user to run
     `/floatman:audit-commit`. Wait for the merge commit.
5. Run the repo's tests for the changed components on `main`. Fail: stop and show the output.
6. As the Claude identity: `GB bug label rm <id> in-progress`,
   `GB bug comment new <id> -m "Merged in <merge-hash>" --non-interactive`, `GB bug status close <id>`.
   Switch identity back.
7. Remote exists (`git remote`): ask, then `GB push <remote>`. Do not push the code branch unless asked.

End with: commit hash, merge hash, ticket status, what was pushed.
