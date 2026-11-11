---
name: ticket-ship
description: Ticket workflow step 5 - squash an approved git-bug ticket branch into one commit on the branch, fast-forward main to it, close the ticket and push, each only after the user says yes. Use for /floatman:ticket-ship or after ticket-review approves. Do not use for a normal "commit this" request outside the ticket workflow - use /floatman:commit for that.
---

# Ticket ship

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** ticket branch with its ticket-implement commits, approved by ticket-review, clean tree.
**Leaves:** on ship - one new commit on `main` (checked out, linear history, no merge commit) holding
all the branch's commits squashed on the branch, ticket branch deleted, ticket closed without `in-progress`,
git-bug pushed. On "Stop" - branch and its commits untouched, ticket still `in-progress`.

Rule: one commit on `main` per ticket. Never create merge commits.

Never commit the squash, merge to `main`, close or push without the user's explicit yes. Never run
the squash `git commit` yourself: it goes through `/floatman:commit`, which only the user can start.
Never commit on `main`: `main` only fast-forwards to the squashed branch.

## Steps

1. Tree not clean (`git status --porcelain`): stop and show it. Never stash or discard.
2. Show `git log --oneline main..<branch>`, `git diff --stat main...<branch>` and the proposed
   commit message (title max 50 chars, body says what and why across all branch commits,
   references the ticket ID).
3. Ask with AskUserQuestion: "Squash to main", "Edit message", "Stop".
   - Edit message: ask what to change, show it again, ask again.
   - Stop (pause the ticket): leave everything as is.
4. Squash on the branch:
   1. `git switch main && git pull --ff-only` (skip the pull if no remote).
   2. `git switch <branch> && git rebase main`.
      Conflicts: stop, show `git diff --name-only --diff-filter=U`, ask the user.
   3. `git reset --soft main`. This folds the branch commits into staged changes; the old commits
      stay reachable in `git reflog`.
   Any step refuses: stop, show the error, ask the user. Do not stash, hard-reset or force on your own.
5. Ask the user to run `/floatman:commit` on the branch with the message, and wait until
   `git log -1` shows the commit and `git rev-list --count main..<branch>` is 1.
6. Merge: `git switch main && git merge --ff-only <branch>`. Refused: stop, show the error, ask the user.
7. Run the repo's tests for the changed components on `main`. Fail: stop and show the output.
8. Delete the ticket branch with `git branch -d <branch>` (never `-D`). Refused: leave it and say so.
9. As the Claude identity: `GB bug label rm <id> in-progress`,
   `GB bug comment new <id> -m "Landed on main in <hash>" --non-interactive`, `GB bug status close <id>`.
   Switch identity back.
10. Remote exists (`git remote`): ask, then `git push <remote> main` and `GB push <remote>`.
    `GB push` fails on SSH auth (its own SSH client can't use the key agent): push the same refs
    with git, never forced: `git push <remote> 'refs/bugs/*:refs/bugs/*' 'refs/identities/*:refs/identities/*'`.

End with: commit hash on main, number of branch commits squashed, ticket status, what was pushed.
