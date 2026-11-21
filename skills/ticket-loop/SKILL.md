---
name: ticket-loop
description: Run the whole ticket workflow - pick, plan, implement, review, ship - one ticket at a time, then offer the next. Use for /floatman:ticket-loop [ticket-id | filter].
argument-hint: "[ticket-id | filter]"
disable-model-invocation: true
---

# Ticket loop

Ticket ID (optional): `$ARGUMENTS`

Runs the floatman ticket skills in order. Each step's own rules apply, including:
ticket-implement commits each round on the ticket branch; never commit to `main`, close or
push without the user's explicit yes.

## Steps

1. One ticket at a time. If the current branch is a ticket branch whose ticket has `in-progress`,
   or the tree has uncommitted changes: ask whether to resume that ticket (jump to the matching step)
   or stop. Never start a second ticket.
2. Choose the ticket.
   - `$ARGUMENTS` is a ticket ID: use it.
   - Otherwise (empty, or free text such as "any backend ticket"): `ticket-recommend` with
     `$ARGUMENTS` as the filter. No ticket chosen: stop.
3. `ticket-pick` with the chosen ID.
4. `ticket-plan`: specs, DRs and design approved in Plannotator first, then the plan. Wait for approval.
5. `ticket-implement`. Plan turns out wrong: back to step 4 with the reason.
6. `ticket-review` (agent review in Plannotator, then your verdict). `changes requested`: back to step 4 with the feedback.
7. `ticket-ship`. User picks "Stop": end the loop here with a summary.
8. Summary in two lines: ticket ID + title, commit hash on main. Ask with AskUserQuestion whether to pick up
   the next ticket. If the conversation is long, suggest `/clear` first, then `/floatman:ticket-loop`.
   Yes without `/clear`: go to step 2 with no ticket ID.
