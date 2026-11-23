---
name: ticket-loop
description: Run the whole ticket workflow - pick, research, plan, implement, review, ship - one ticket at a time, then offer the next. Use for /floatman:ticket-loop [ticket-id | filter].
argument-hint: "[ticket-id | filter]"
disable-model-invocation: true
---

# Ticket loop

Ticket ID (optional): `$ARGUMENTS`

Runs the floatman ticket skills in order. Each step's own rules apply, including:
ticket-implement commits each round on the ticket branch. Every commit goes through
`floatman:commit`, run by you: it asks the user yes or no; never ask the user to type it. Never
commit to `main`, close or push without the user's explicit yes.

## Steps

1. One ticket at a time. If the current branch is a ticket branch whose ticket has `in-progress`,
   or the tree has uncommitted changes: ask whether to resume that ticket (jump to the matching step)
   or stop. Never start a second ticket. Stop: tell the user what is open (branch, ticket,
   uncommitted files) and the next steps: finish or commit that work (or ask Claude to resume),
   then run `/floatman:ticket-loop` again. Resuming before implement without the research file: run
   step 4 first.
2. Choose the ticket.
   - `$ARGUMENTS` is a ticket ID: use it.
   - Otherwise (empty, or free text such as "any backend ticket"): `ticket-recommend` with
     `$ARGUMENTS` as the filter. No ticket chosen: stop.
3. `ticket-pick` with the chosen ID.
4. `ticket-research`: read-only subagents research the ticket; summary in the scratchpad.
5. `ticket-plan`: specs, DRs and design approved in Plannotator first, then the plan. Wait for approval.
6. `ticket-implement`. Plan turns out wrong: back to step 5 with the reason.
7. `ticket-review` (reviewer subagents, fixes until clean, then your verdict in Plannotator).
   `changes requested`: back to step 5 with the feedback.
8. `ticket-ship`. User picks "Stop": end the loop here with a summary.
9. Summary in two lines: ticket ID + title, commit hash on main. Then ask whether to start the next
   ticket, in the Plannotator Inbox as a `:::question` when the `plannotator_inbox` tool is available
   (end your turn and wait), else with AskUserQuestion. Choices: "Clear and continue", "Continue here",
   "Stop". Recommended: "Clear and continue" - each ticket should start with fresh context.
   - "Clear and continue": tell the user to run `/clear`, then `/floatman:ticket-loop`, and end the
     loop. Do not start the next ticket in this conversation.
   - "Continue here": go to step 2 with no ticket ID.
   - "Stop": end the loop. Tell the user: when ready, run `/clear`, then `/floatman:ticket-loop`.
