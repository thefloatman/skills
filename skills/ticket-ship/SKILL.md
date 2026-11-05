---
name: ticket-ship
description: Ticket workflow step 5 - land an approved git-bug ticket on main as one commit per session, close the ticket and push, each only after the user says yes. Use for /floatman:ticket-ship or after ticket-review approves. Do not use for a normal "commit this" request outside the ticket workflow - use /floatman:audit-commit for that.
---

# Ticket ship

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** ticket branch, uncommitted changes approved by ticket-review.
**Leaves:** on full ship - one new commit on `main` (checked out, linear history, no merge commit),
ticket branch deleted, ticket closed without `in-progress`, git-bug pushed.
On "Commit on branch" - one commit on the ticket branch, ticket still `in-progress`.

Rule: one commit per ticket per session. Never squash commits from earlier sessions together,
and never create merge commits.

Never commit, close or push without the user's explicit yes. Never run `git commit` yourself:
commits go through `/floatman:audit-commit`, which only the user can start.

## Steps

1. Show the proposed commit message (title max 50 chars, body says what and why, references the
   ticket ID) and `git diff --stat`.
2. Ask with AskUserQuestion: "Commit to main", "Commit on branch", "Edit message", "Stop".
   - Edit message: ask what to change, show it again, ask again.
   - Stop: leave everything as is.
   - Commit on branch (pause the ticket): stage only the ticket's files, ask the user to run
     `/floatman:audit-commit`, and stop after the commit.
3. Commit to main. Count earlier session commits: `git rev-list --count main..<branch>`.
   - **0** (usual case): take the uncommitted changes to main with `git switch main`, then
     `git pull --ff-only`. Either refuses because of conflicting changes: stop, show the error,
     ask the user. Do not stash, reset or force on your own.
   - **1 or more:** stage the ticket's files and ask the user to run `/floatman:audit-commit` on the branch.
     Then `git rebase main`, then `git switch main && git pull --ff-only && git merge --ff-only <branch>`.
     Rebase conflicts: stop, show `git diff --name-only --diff-filter=U`, ask the user.
4. In the **0** case: stage only the files the ticket changed (never `git add -A` or `git add .`),
   ask the user to run `/floatman:audit-commit` on `main`, and wait until `git log -1` shows the commit.
5. Run the repo's tests for the changed components on `main`. Fail: stop and show the output.
6. Delete the ticket branch with `git branch -d <branch>` (never `-D`). Refused: leave it and say so.
7. As the Claude identity: `GB bug label rm <id> in-progress`,
   `GB bug comment new <id> -m "Landed on main in <hash>" --non-interactive`, `GB bug status close <id>`.
   Switch identity back.
8. Remote exists (`git remote`): ask, then `git push <remote> main` and `GB push <remote>`.

End with: commit hash(es) on main, ticket status, what was pushed.
