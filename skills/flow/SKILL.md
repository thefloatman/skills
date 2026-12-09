---
name: flow
description: One entry point from idea to shipped ticket - turn "I want to fix X" into a ticket, or recommend one when there is no idea, then run the ticket loop on it. Use when the user asks for floatman flow [idea | ticket-id | filter].
argument-hint: "[idea | ticket-id | filter]"
disable-model-invocation: true
---

# Flow

Request (optional): `$ARGUMENTS`

Routes the request to the floatman ticket skills, then runs the loop. Each skill's own rules apply.

Every question, stop and summary goes to the user per [ask.md](../commit/reference/ask.md)
(Plannotator Inbox first), on the thread `Flow: <short request>`. Write that name to the marker
file ask.md names before the first message, so terminal prompts reach the thread too.

## Steps

1. Same check as ticket-loop step 1: a ticket branch whose ticket has `in-progress`, or uncommitted
   changes: ask whether to resume that ticket (go to step 3 with its ID) or stop. Never start a second ticket.
   Ask per [ask.md](../commit/reference/ask.md). Stop: tell the user the next steps as ticket-loop step 1 does.
2. Choose the ticket from `$ARGUMENTS`:
   - A ticket ID (**show** finds it, see [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md)): use it.
   - Empty, a request for advice ("I don't know, recommend me", "what next?") or a filter
     ("any backend ticket"): `ticket-recommend`, with the filter if there is one.
   - Work to do ("I want to fix X", "add Y"): `ticket-creation` with it as the idea.
     It created several tickets: ask which one to start, per ask.md; `Recommended:` the one the
     others depend on.
     It updated or merged into a ticket: use that ticket's ID.
   - Unclear whether it is an idea or a filter: ask per ask.md, "Create a ticket" or
     "Recommend from existing".
   No ticket chosen or created (user stopped): report the stop per ask.md, delete the marker, stop.
3. Run the loop: read [../ticket-loop/SKILL.md](../ticket-loop/SKILL.md) and follow it from step 3
   with the chosen ID (ticket-loop cannot be invoked as a skill).
