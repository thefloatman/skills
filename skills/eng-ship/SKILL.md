---
name: eng-ship
description: Ticket workflow step 6 - squash an approved ticket branch into one commit on the branch, fast-forward main to it, close the ticket and push, each only after the user says yes. Use when the user asks for floatman eng-ship, or after eng-review approves. Do not use for a normal "commit this" request outside the ticket workflow - use floatman commit for that.
---

# Ticket ship

Ticket operations (**bold** names): [project files](reference/harness.md#project-files).

**Input:** ticket branch with its round's commits, approved by its loop's review (eng-review;
design-review in loop-design; docs-review in loop-docs; eng-review in loop-qa), clean tree.
**Leaves:** on ship - one new commit on `main` (checked out, linear history, no merge commit) holding
all the branch's commits squashed on the branch, ticket branch deleted, ticket closed without `in-progress`,
ticket data synced. On "Stop" - branch and its commits untouched, ticket still `in-progress`.

Rule: one commit on `main` per ticket. Never create merge commits.

Never commit the squash, merge to `main`, close or push without the user's explicit yes. Never run
the squash `git commit` yourself: it goes through `floatman:commit`.
Never commit on `main`: `main` only fast-forwards to the squashed branch.

## Steps

1. Tree not clean (`git status --porcelain`): stop and show it. Never stash or discard.
2. Show `git log --oneline main..<branch>`, `git diff --stat main...<branch>` and the proposed
   commit message (title max 50 chars, body says what and why across all branch commits,
   ends with `Ticket: TICKET<NNN> (<id>)`).
3. Ask "Squash to main", "Edit message", "Stop", per [ask.md](reference/ask.md).
   - Edit message: ask what to change, show it again, ask again.
   - Stop (pause the ticket): leave everything as is. Tell the user: branch `<branch>` and its
     commits are untouched, the ticket is still `in-progress`. Next steps: to ship later, run
     `/floatman:eng-ship` on that branch (or `/floatman:loop-engineering`, which resumes it); to
     change the code first, run `/floatman:pm-ticket-plan` with what should change.
4. Squash on the branch:
   1. `git switch main && git pull --ff-only` (skip the pull if no remote).
   2. `git switch <branch> && git rebase main`.
      Conflicts: stop, show `git diff --name-only --diff-filter=U`, ask the user.
   3. AI Session Logs (a `## AI Session Logs` section in root `AGENTS.md`): save
      `git rev-list main..<branch>` as the squashed commits, for step 5.
   4. `git reset --soft main`. This folds the branch commits into staged changes; the old commits
      stay reachable in `git reflog`.
   Any step refuses: stop, show the error, ask the user. Do not stash, hard-reset or force on your own.
5. Run `floatman:commit` on the branch with the approved message; the "Squash to main" answer is
   its yes. Check that `git rev-list --count main..<branch>` is 1.
   AI Session Logs: add the squashed commits' notes to the new commit's note
   (the script sits in the commit skill):
   `python3 <skill base directory>/../commit/scripts/ai_log_note.py HEAD --carry <squashed commits>`.
6. Merge: `git switch main && git merge --ff-only <branch>`. Refused: stop, show the error, ask the user.
7. Run the repo's tests for the changed components on `main`. Fail: stop and show the output.
8. Delete the ticket branch with `git branch -d <branch>` (never `-D`). Refused: leave it and say so.
9. As Claude: **close** the ticket with the comment "Landed on main in <hash>".
10. Remote exists (`git remote`): show `git log --oneline <remote>/main..main` and ask "Yes" or
    "No" to push, the same way as step 3.
    - Yes: `git push <remote> main`, then **sync** `<remote>`. AI Session Logs: also
      `git push <remote> refs/notes/ai-logs`. Push refused: stop, show the error,
      never force.
    - No: push nothing. Tell the user `main` is N commits ahead of `<remote>/main` and the ticket
      data is not synced. Next steps: run `git push <remote> main` (and `refs/notes/ai-logs`), then the platform's **sync**
      command from the reference (git-bug: `GB push <remote>`, e.g. `scripts/gb push <remote>`; Markdown, Jira, Trello: nothing),
      or ask Claude to push.

End with: commit hash on main, number of branch commits squashed, ticket status, what was pushed.
