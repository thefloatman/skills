---
name: flow
description: One entry point for floatman work - sort the request into a subset (engineering, design, docs, QA), turn an idea into a ticket or recommend one with the project management skills, then run that subset's skills on it. Use when the user asks for floatman flow [idea | ticket-id | filter | files].
argument-hint: "[idea | ticket-id | filter | files]"
disable-model-invocation: true
---

# Flow

Request (optional): `$ARGUMENTS`

Routes the request to one subset of floatman skills. Each skill's own rules apply.

| Subset | Skills | Flow runs |
|---|---|---|
| Project management (shared) | `pm-ticket-creation`, `pm-grill`, `pm-ticket-recommend`, `pm-ticket-pick`, `pm-ticket-research`, `pm-ticket-plan`, `pm-init-project`, `pm-upgrade-project` | Ticket choice for the other subsets |
| Engineering | `loop-engineering`, `eng-implement`, `eng-review`, `eng-ship` | `loop-engineering` |
| Design | `design-init`, `design-ticket`, `design-review` | `design-ticket` |
| Docs | `docs-review`, `docs-visuals` | `docs-review` or `docs-visuals` |
| QA | `loop-qa`, `qa-test-cases`, `qa-test-build` | `loop-qa` |

Every question, stop and summary goes to the user per [ask.md](../commit/reference/ask.md)
(Plannotator Inbox first), on the thread `Flow: <short request>`. Write that name to the marker
file ask.md names before the first message, so terminal prompts reach the thread too.

## Steps

0. Run the [version check](../commit/reference/harness.md#version-check); it never blocks.
1. Choose the subset from `$ARGUMENTS`:
   - A ticket ID (**show** finds it, see [../pm-ticket-pick/reference/tickets.md](../pm-ticket-pick/reference/tickets.md)):
     go to step 5 with it; its label decides.
   - Grill words ("grill me", "stress-test this plan", "poke holes in"): run `pm-grill` with the
     topic. Then a one-line summary, delete the marker, stop.
   - Design words ("design the screen", "mockup", "wireframe"): Design.
   - Doc files or doc words ("review this spec", "add diagrams to the docs"): Docs.
   - Testing words ("test cases", "write tests for", "e2e", "QA this"): QA.
   - Anything else (an idea, a filter, empty): Engineering.
   - Unclear: ask per ask.md, choices "Engineering", "Design", "Docs", "QA".
   Returns the subset.
2. QA with a feature, not a ticket: read [../loop-qa/SKILL.md](../loop-qa/SKILL.md) and follow it
   from step 1 with the feature (loop-qa cannot be invoked as a skill).
3. Docs with files, not a ticket: `docs-visuals` when the request asks for diagrams, else
   `docs-review`, with the files from `$ARGUMENTS`. Then a one-line summary, delete the marker, stop.
4. Engineering: same check as loop-engineering step 1: a ticket branch whose ticket has
   `in-progress`, or uncommitted changes: ask whether to resume that ticket (go to step 6 with its
   ID) or stop. Never start a second ticket. Ask per [ask.md](../commit/reference/ask.md). Stop:
   tell the user the next steps as loop-engineering step 1 does.
5. Choose the ticket with the project management skills:
   - A ticket ID: use it.
   - Empty, a request for advice ("I don't know, recommend me", "what next?") or a filter
     ("any backend ticket"): `pm-ticket-recommend`, with the filter if there is one, plus
     `subset:<subset>` when step 1 chose Design, Docs or QA.
   - Work to do ("I want to fix X", "add Y"): `pm-ticket-creation` with it as the idea.
     It created several tickets: ask which one to start, per ask.md; `Recommended:` the one the
     others depend on.
     It updated or merged into a ticket: use that ticket's ID.
   - Unclear whether it is an idea or a filter: ask per ask.md, "Create a ticket" or
     "Recommend from existing".
   No ticket chosen or created (user stopped): report the stop per ask.md, delete the marker, stop.
   - The ticket has no `subset:` label: propose one (`type:test` → `qa`, `type:docs` → `docs`,
     else `engineering`), ask per ask.md, then **label-add** it.
   Returns the ticket ID and its `subset:`. The label wins over step 1's guess.
6. Run the ticket's subset. The loops cannot be invoked as skills: read their `SKILL.md` and follow it.
   - `engineering`, `docs`, `other`: [../loop-engineering/SKILL.md](../loop-engineering/SKILL.md)
     from step 3. Not yet engineering-checked (came in by ID): run step 4 first. A docs ticket's
     implement writes the docs; an `other` ticket's plan says what "done" is.
   - `design`: `design-ticket` with the ID. Then a one-line summary, delete the marker, stop.
   - `qa`: [../loop-qa/SKILL.md](../loop-qa/SKILL.md) from step 1 with the ID.
