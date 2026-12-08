---
name: ticket-recommend
description: Recommend the next ticket (Markdown, git-bug, Jira or Trello) to work on - rank open tickets by dependencies, bugs first, current story, age - and let the user choose one. Use for /floatman:ticket-recommend [filter] or when ticket-loop has no ticket ID. Read-only - does not pick, label or branch.
argument-hint: "[filter]"
---

# Ticket recommend

Filter (optional): `$ARGUMENTS`

Ticket operations (**bold** names): [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).

**Input:** a git repo with tickets on its platform. Optional free-text filter, such as "any backend ticket".
**Leaves:** one chosen ticket ID. No ticket, branch or file changes.

## Steps

1. Find the platform in `AGENTS.md`, run its adapter's setup. **list-open**, without `in-progress`
   or `blocked`. Apply the filter. None left: say so and stop.
   10 or more candidates: hand steps 2-3 to one read-only subagent (Agent tool, `model: "haiku"`,
   type `Explore` if listed, else `general-purpose` told never to edit or change state). Give it the
   candidate IDs, the adapter's **show** and **comments** commands and the ranking below. It returns
   only JSON, at most 3 items, best first: `[{"id": "...", "title": "...", "reason": "..."}]`.
   Then go to step 4. Fewer than 10: do steps 2-3 yourself.
2. Read the candidates' bodies and comments (**show**, **comments**) for dependencies.
3. Rank them:
   1. Not waiting on another open ticket (body/comments name an open ticket ID, or say "depends on"/"after").
   2. Unblocks others (other tickets depend on it; ADR, spec or interface tickets before their implementation).
   3. `type:bug` before other types.
   4. Same `story:` as the last shipped ticket (newest `Ticket: TICKET<NNN> (<id>)` or `Ticket: <id>` in `git log main`), so an epic gets finished.
   5. Oldest first.
4. Ask per [ask.md](../commit/reference/ask.md): the top 3 as choices, label `<id> <short title>`,
   then the one-line reason from the ranking; `Recommended:` the first. The user can type another
   ID through "Other".

End with: chosen ticket ID + title. Called on its own (not from ticket-loop): next step `/floatman:ticket-loop <id>`.
