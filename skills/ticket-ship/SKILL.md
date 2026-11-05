---
name: ticket-ship
description: Ticket workflow step 5 - squash an approved git-bug ticket branch into one commit on main, close the ticket and push, each only after the user says yes. Use for /floatman:ticket-ship or after ticket-review approves. Do not use for a normal "commit this" request outside the ticket workflow - use /floatman:commit for that.
---

# Ticket ship

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** ticket branch with its ticket-implement commits, approved by ticket-review, clean tree.
**Leaves:** on ship - one new commit on `main` (checked out, linear history, no merge commit) holding
all the branch's commits squashed, ticket branch deleted, ticket closed without `in-progress`,
git-bug pushed. On "Stop" - branch and its commits untouched, ticket still `in-progress`.

Rule: one commit on `main` per ticket. Never create merge commits.

Never commit to `main`, close or push without the user's explicit yes. Never run `git commit` on
`main` yourself: that commit goes through `/floatman:commit`, which only the user can start.

## Steps

1. Tree not clean (`git status --porcelain`): stop and show it. Never stash or discard.
2. Show `git log --oneline main..<branch>`, `git diff --stat main...<branch>` and the proposed
   commit message (title max 50 chars, body says what and why across all branch commits,
   references the ticket ID).
3. Ask with AskUserQuestion: "Squash to main", "Edit message", "Stop".
   - Edit message: ask what to change, show it again, ask again.
   - Stop (pause the ticket): leave everything as is.
4. Squash to main:
   1. `git switch main && git pull --ff-only` (skip the pull if no remote).
   2. `git switch <branch> && git rebase main`, so the branch tree equals what lands on `main`.
      Conflicts: stop, show `git diff --name-only --diff-filter=U`, ask the user.
   3. `git switch main && git merge --squash <branch>`. This stages the whole ticket.
   Any step refuses: stop, show the error, ask the user. Do not stash, reset or force on your own.
5. Ask the user to run `/floatman:commit` on `main` with the message, and wait until `git log -1`
   shows the commit.
6. Run the repo's tests for the changed components on `main`. Fail: stop and show the output.
7. Delete the ticket branch. A squash leaves it unmerged, so `git branch -d` refuses. Only if
   `git diff --quiet <branch> main` exits 0: `git branch -D <branch>`. Otherwise keep it and say so.
8. As the Claude identity: `GB bug label rm <id> in-progress`,
   `GB bug comment new <id> -m "Landed on main in <hash>" --non-interactive`, `GB bug status close <id>`.
   Switch identity back.
9. Remote exists (`git remote`): ask, then `git push <remote> main` and `GB push <remote>`.

End with: commit hash on main, number of branch commits squashed, ticket status, what was pushed.
