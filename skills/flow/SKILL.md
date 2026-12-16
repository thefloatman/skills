---
name: flow
description: One entry point from idea to finished work for a solo developer - an idea goes through loop-pm (grill, spec, tickets), then each ticket through its subset's loop (design, engineering, QA, docs), stopping after each loop to ask before going on; a ticket ID, a filter or a small change goes straight to the right loop; an idea to keep for later goes to idea, something broken to fix. Use when the user asks for floatman flow [idea | ticket-id | filter | files].
argument-hint: "[idea | ticket-id | filter | files]"
disable-model-invocation: true
---

# Flow

Request (optional): `$ARGUMENTS`

Routes the request to the floatman loops and runs them one after another. Each skill's own rules
apply. flow needs every floatman skill installed (`npx skills add thefloatman/floatman-skills
--skill '*'`, or the Claude Code plugin): the loops are user-invoked skills, so flow reads their
`SKILL.md` next to its own folder and follows it.

| Ticket `subset:` | Loop |
|---|---|
| (an idea, no ticket yet) | [loop-pm](../loop-pm/SKILL.md): grill, spec, split into tickets |
| `design` | [loop-design](../loop-design/SKILL.md) |
| `engineering`, `other` | [loop-engineering](../loop-engineering/SKILL.md) |
| `qa` | [loop-qa](../loop-qa/SKILL.md) |
| `docs` | [loop-docs](../loop-docs/SKILL.md) |
| (an idea to keep for later) | [idea](../idea/SKILL.md): grill, spec, one ticket, then stop |
| (something broken, no ticket) | [fix](../fix/SKILL.md): small fix, one review at the end |

Every question, stop and summary goes to the user per [ask.md](reference/ask.md)
(Plannotator Inbox first), on the thread `Flow: <short request>`. Write that name to the marker
file ask.md names before the first message, so terminal prompts reach the thread too; the loops
reuse it. Ticket operations (**bold**): [project files](reference/harness.md#project-files).

**Full or lite:** read the `Flow:` line in the project's `AGENTS.md`. No line means `full`
(no `AGENTS.md` too): skip the **Lite** lines below. `Flow: lite`: follow them; they send the work
down the short path in [lite.md](reference/lite.md).

## Steps

0. Run the [version check](reference/harness.md#version-check); it never blocks.
1. **Resume.** A ticket branch whose ticket has `in-progress`, or uncommitted changes: ask per
   ask.md whether to resume that ticket (step 4 with its ID) or stop. Never start a second ticket.
   Stop: say what is open and to run `/floatman:flow` again when it is done.
   **Lite:** resume in lite.md, with or without a ticket. The branch has commits ahead of `main`: its
   loop started it, so step 4.
2. **Read the request** from `$ARGUMENTS`:
   - A ticket ID (**show** finds it): step 4 with it.
   - Grill words ("grill me", "poke holes in"): `pm-grill` with the topic, then stop.
   - Park words ("save this idea", "for later", "just capture it"): follow idea with it, then stop.
   - Something broken that should work again ("X crashes", "test Y fails", an error): follow fix
     with it, then stop. Fix stops as too big: the small-change route below.
   - Doc files to review or illustrate ("review this spec", "add diagrams to X"): `docs-review` or
     `docs-visuals` on them, then stop.
   - A filter or a request for advice ("any backend ticket", "what next?", empty):
     `pm-ticket-recommend` with it, then step 4 with the chosen ticket. None chosen: stop.
   - A small change, one ticket's worth ("rename Y", "add a flag to Z"): `pm-ticket-creation`
     with it, then step 4 with the ticket (several created: the one the others depend on).
   - An idea, a feature or a product ("build X", "I want users to Y"): step 3.
   - Unclear between the last two: ask per ask.md, "One ticket" or "Spec and split (loop-pm)".
     Unclear between a broken thing and a change: ask "Quick fix (fix)" or "One ticket".
   - **Lite:** a ticket ID, a small change or an idea: follow lite.md with it, then stop. A ticket
     from `pm-ticket-recommend` too; rank the tickets yourself, no subagent. Unclear between a
     small change and an idea: ask `Small change` or `One ticket`. The other requests: as above.
3. **Plan the idea.** Follow loop-pm with the idea. It ends with the story's tickets and the one to
   start. Ask per ask.md before going on: `Start <ticket> (<subset>)`, `Stop`.
   **Lite:** only for an idea whose user picked `Full flow for this idea`. It stays full to its
   end: steps 4-6 as they are.
4. **Run the ticket's loop.** Read its `subset:` (none: propose one, `type:test` → `qa`,
   `type:docs` → `docs`, else `engineering`; ask per ask.md, then **label-add** it). Follow that
   loop's `SKILL.md` with the ticket ID, up to its summary. Skip the loop's own "next ticket"
   question: flow asks it in step 5.
5. **Next.** `pm-ticket-recommend` within the same story (any subset); none left: the story is
   done, go to step 6. Ask per ask.md: `Clear and continue`, `Continue here`, `Stop`, naming the
   next ticket and its subset. Recommended: `Clear and continue` (fresh context per ticket).
   - `Clear and continue`: send an `:::action` block per ask.md: run `/clear`, then
     `/floatman:flow <next ticket>`. End here.
   - `Continue here`: step 4 with the next ticket.
   - `Stop`: tell the user to run `/floatman:flow <next ticket>` when ready. End here.
   - **Lite:** `Clear and continue` and `Stop` name `/floatman:loop-<subset> <next ticket>` instead
     (`other`: `loop-engineering`), since flow would take the short path.
6. **Done.** Summary: the story, its tickets with their commits on `main`, anything left open.
   Delete the marker.
