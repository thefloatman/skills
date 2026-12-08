---
name: ticket-research
description: Ticket workflow step 2 - research the current ticket with read-only subagents (code, docs and related tickets, external docs) and save one merged summary for ticket-plan. Use for /floatman:ticket-research, after ticket-pick, or when ticket-plan finds no research for the ticket. Do not use to plan or to change code.
---

# Ticket research

Ticket operations (**bold** names): [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).

**Input:** on a ticket branch with an `in-progress` ticket (ID is in the branch name).
Optional: a question ticket-plan sends back.
**Leaves:** `<scratchpad>/research/TICKET<NNN>.md` and a short summary in chat. Scratchpad only,
never committed: no file in the repo or on the ticket changes.

## Steps

1. Get the ticket ID from the branch. **show** and **comments** the ticket yourself: the subagents
   get its text, not the ID.
2. **Research.** Spawn the subagents in ONE message (Agent tool), so they run in parallel. Type
   `Explore` if listed, else `general-purpose` told never to edit, write or run anything that changes
   state. Each gets the ticket text, one focus and the model named for it (Agent tool `model`), so
   reading runs on a cheaper model and you keep the judgment:
   - **Code** (`sonnet`): files, functions and patterns the ticket touches; what to reuse; callers
     and tests the change must reach.
   - **Context** (`haiku`): related specs and DRs under `docs/` (in the floatman folder:
     [tickets.md](../ticket-pick/reference/tickets.md#floatman-folder)), `AGENTS.md` rules that apply,
     related tickets (**list-open**, **list-closed**), `git log` on the touched paths.
   - **External** (`haiku`), only when the ticket names a library, API or service: its current docs
     (context7, else the web).

   Ask each for a summary only: at most 40 lines, every claim with `file:line` or a URL, no file
   dumps. Say "nothing found" rather than guess.
3. **Merge** into `<scratchpad>/research/TICKET<NNN>.md`, sections: Ticket, Relevant code, Reuse,
   Docs & related tickets, External, Open questions, Risks. Drop duplicates. Mark a claim you did not
   check `(unverified)`. Then run `floatman:doc-visuals` on the file: it adds an "as is" Mermaid map
   of the code path the ticket touches under Relevant code.
4. Called again with a question (revision round): research only that question, one subagent (`sonnet`), and
   append a dated section to the same file.

End with: the file path, a 5-line summary, and the open questions.
