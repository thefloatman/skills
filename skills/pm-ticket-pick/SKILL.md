---
name: pm-ticket-pick
description: Ticket workflow step 1 - pick a ticket (Markdown, git-bug, Jira or Trello), mark it in-progress and create its branch from up-to-date main. Use when the user asks for floatman pm-ticket-pick [ticket-id], or when loop-engineering starts a ticket. Do not use to just list or read tickets, or when a ticket is already in progress on the current branch.
argument-hint: "[ticket-id]"
---

# Ticket pick

Ticket ID (optional): `$ARGUMENTS`

Ticket operations (**bold** names), platform choice and adapters: [reference/tickets.md](reference/tickets.md).

**Input:** a git repo with tickets on its platform. Optional ticket ID.
**Leaves:** ticket branch checked out from fresh `main`, ticket marked `in-progress`, no file changes.

## Steps

1. Read the repo's `AGENTS.md` / `CLAUDE.md`. Its rules override this skill. Find the ticket
   platform and run its adapter's setup.
2. Choose the ticket:
   - ID given: use it. Not found: stop. Closed, `in-progress` or `blocked`: ask the user yes or no
     to pick it anyway, per [ask.md](../commit/reference/ask.md). No: stop, nothing changed. Tell the user its status and the next steps:
     pick another with `/floatman:pm-ticket-pick <id>`, or get one with `/floatman:pm-ticket-recommend`.
   - No ID: **list-open**. Take the oldest without `in-progress` or `blocked`.
     None left: tell the user and stop.
3. Read it in full: **show** and **comments**. Read every doc or file it links.
4. Tree must be clean (`git status --porcelain` empty). Not clean: stop and show it. Never stash or discard.
5. Update main: `git switch main && git pull --ff-only` (skip the pull if no remote). Pull fails: stop.
6. Branch name per the reference. Needs a `type:` label and there is none: ask the user, per
   [ask.md](../commit/reference/ask.md).
   Branch already exists: ask yes or no to reuse it, per [ask.md](../commit/reference/ask.md). No: stop, the ticket is not started. Tell the
   user the next steps: rename the old branch (`git branch -m <branch> <branch>-old`), then run
   `/floatman:pm-ticket-pick <id>` again. Else `git switch -c <branch>`.
7. As Claude: **start** the ticket.

End with: number, ticket ID + title, labels, branch, a 3-5 line summary of the ticket and its acceptance criteria
(or "no acceptance criteria stated").
