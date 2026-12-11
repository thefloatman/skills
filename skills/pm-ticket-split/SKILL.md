---
name: pm-ticket-split
description: Split an approved story spec into small, ordered tickets - vertical slices that each ship value, one subset each (design, engineering, docs, qa), with Given-When-Then criteria and Depends on links - then file them all through pm-ticket-creation in one preview. Use when the user asks for floatman pm-ticket-split [spec], or from loop-pm. Do not use for a single idea (pm-ticket-creation).
argument-hint: "[spec path]"
---

# Ticket split

Spec (optional, else the newest under `docs/specs/<story>/`): `$ARGUMENTS`

Ticket operations (**bold** names): [project files](reference/harness.md#project-files).
Missing skills: [harness.md](reference/harness.md#missing-skills). Questions: [ask.md](reference/ask.md).

**Input:** an approved story spec (`docs/specs/<story>/product.md`).
**Leaves:** the spec's tickets filed on the platform, each with its `story:`, `subset:`, criteria
and `Depends on` links, and the spec linked from each. No code.

## Steps

1. **Read** the spec, its `tech.md`, and open tickets of the same story (**list-open**): never
   draft a ticket that already exists. Returns: the flows and criteria to cover.
2. **Slice.** Draft tickets in `<scratchpad>/split/<story>.md`:
   - Vertical slices: each one ships something a user or tester can see, end to end. Not "backend
     part" and "frontend part".
   - One subset each: screens before the code that needs them (`design` ticket, the
     `engineering` ticket `Depends on` it); docs and QA work as their own tickets only when they
     are more than a line in an engineering ticket.
   - Each: title, user story, Given-When-Then criteria from the spec, `subset:`, `type:`,
     components, `Depends on` the drafts it needs. Small: one loop round each.
   - Every acceptance line of the spec lands in exactly one ticket.
   Returns: the drafts in build order.
3. **Check** with the user per ask.md: the list (title, subset, depends on) and the spec lines
   each covers. Changes: redraft.
4. **File** with `floatman:pm-ticket-creation`, giving it the drafts file as the idea: the drafts
   answer its interview, so it asks only what is missing, then shows one preview for all of them
   and creates them in dependency order. Each body links the spec under Technical notes.

End with: the tickets created (ID, title, subset, depends on), and the next step
(`floatman:pm-ticket-recommend` to start the first one).
