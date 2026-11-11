---
name: ticket-recommend
description: Recommend the next git-bug ticket to work on - rank open tickets by dependencies, bugs first, current story, age - and let the user choose one. Use for /floatman:ticket-recommend [filter] or when ticket-loop has no ticket ID. Read-only - does not pick, label or branch.
argument-hint: "[filter]"
---

# Ticket recommend

Filter (optional): `$ARGUMENTS`

Commands: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** a git repo with git-bug tickets. Optional free-text filter, such as "any backend ticket".
**Leaves:** one chosen ticket ID. No ticket, branch or file changes.

## Steps

1. List open tickets without `in-progress` or `blocked` (`GB bug status:open --by creation -f json`).
   Apply the filter. None left: say so and stop.
2. Read the candidates' bodies and comments (`GB bug show <id>`, `GB bug comment <id>`) for dependencies.
3. Rank them:
   1. Not waiting on another open ticket (body/comments name an open ticket ID, or say "depends on"/"after").
   2. Unblocks others (other tickets depend on it; ADR, spec or interface tickets before their implementation).
   3. `type:bug` before other types.
   4. Same `story:` as the last shipped ticket (newest `Ticket: <id>` in `git log main`), so an epic gets finished.
   5. Oldest first.
4. Ask with AskUserQuestion: the top 3 as options, label `<id> <short title>`, description = one-line
   reason from the ranking. The user can type another ID through "Other".

End with: chosen ticket ID + title. Called on its own (not from ticket-loop): next step `/floatman:ticket-loop <id>`.
