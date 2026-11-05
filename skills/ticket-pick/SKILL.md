---
name: ticket-pick
description: Ticket workflow step 1 - pick a git-bug ticket, label it in-progress and create its branch from up-to-date main. Use for /floatman:ticket-pick [ticket-id] or when ticket-loop starts a ticket. Do not use to just list or read tickets, or when a ticket is already in progress on the current branch.
argument-hint: "[ticket-id]"
---

# Ticket pick

Ticket ID (optional): `$ARGUMENTS`

Commands and identity switching: [reference/git-bug.md](reference/git-bug.md). `GB` = `scripts/gb` if present, else `git-bug`.

**Input:** a git repo with git-bug tickets. Optional ticket ID.
**Leaves:** ticket branch checked out from fresh `main`, ticket labelled `in-progress`, no file changes.

## Steps

1. Read the repo's `AGENTS.md` / `CLAUDE.md`. Its rules override this skill.
2. Choose the ticket:
   - ID given: use it. Not found: stop. Closed, `in-progress` or `blocked`: ask the user first.
   - No ID: `GB bug status:open --by creation -f json`. Take the oldest without `in-progress` or `blocked`.
     None left: tell the user and stop.
3. Read it in full: `GB bug show <id>` and `GB bug comment <id>`. Read every doc or file it links.
4. Tree must be clean (`git status --porcelain` empty). Not clean: stop and show it. Never stash or discard.
5. Update main: `git switch main && git pull --ff-only` (skip the pull if no remote). Pull fails: stop.
6. Branch name per the reference. Needs a `type:` label and there is none: ask the user.
   Branch already exists: ask whether to reuse it. Else `git switch -c <branch>`.
7. As the Claude identity: `GB bug label new <id> in-progress`. Switch identity back.

End with: ticket ID + title, labels, branch, a 3-5 line summary of the ticket and its acceptance criteria
(or "no acceptance criteria stated").
