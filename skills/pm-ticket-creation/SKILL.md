---
name: pm-ticket-creation
description: Create a developer-ready ticket (Markdown, git-bug, Jira or Trello) through a step-by-step interview - user story, duplicate check, Given-When-Then acceptance criteria, dependencies, INVEST check - then file it with the repo's labels, or update or merge a matching ticket. Use when the user asks for floatman pm-ticket-creation [idea]. Do not use to pick or plan a ticket.
argument-hint: "[feature or problem]"
---

# Ticket creation

Idea (optional): `$ARGUMENTS`

Ticket operations (**bold** names): [project files](reference/harness.md#project-files).

**Input:** a git repo with a ticket platform. Optional one-line idea.
**Leaves:** one or more new open tickets, or an updated ticket, or a new ticket plus the merged one
closed. Each ticket has a `type:` label, a `subset:` label, a `story:` label and
component labels. No code or file changes.

Act as an Agile coach. Interview in rounds per [grilling.md](reference/grilling.md):
step 2 settles the goal first; then the open questions of steps 4 and 5 form the frontier, asked
together, each with a recommended answer, round after round until none is left. Look facts up
(code, tickets) instead of asking them. Each question follows [ask.md](reference/ask.md)
(an open answer in the Inbox is a `:::question-text`). Every question comes with one concrete example.
Take examples from the repo's own domain (`README.md`, open tickets); none fits: use the
e-commerce example given in the stage.

## Steps

1. Read the repo's `AGENTS.md` / `CLAUDE.md`: allowed `type:`, `story:` and component labels, and
   rules for specs or DRs. Its rules override this skill. Find the ticket platform and run its
   adapter's setup. **list-open** for dependencies. Read `docs/GLOSSARY.md` (under the floatman
   folder) if it exists: challenge and sharpen terms against it during the interview
   (grilling.md, Glossary). Terms settled here go in the body's `Terms:` section; this skill writes
   no repo file, pm-ticket-plan adds them to the glossary.
2. **Core goal and persona.** No idea given: ask what feature or problem to address. Shape it into
   "As a [persona], I want [action], so that [value]."
   Example: "As a returning shopper, I want to save items to a wishlist, so that I can buy them
   later without searching again."
   A bug instead of a feature: ask for steps, actual and expected behavior instead of a story.
   A drafts file from pm-ticket-split: each draft already answers steps 2, 4, 5 and 7; check and
   ask only what is missing, then go on as several tickets (one preview for all).
3. **Duplicate check.** Compare the goal, persona and draft title with all tickets
   (**list-open** and **list-closed**). Same component and an overlapping title or goal first;
   read the likely ones in full (**show**, **comments**).
   - No match: say "No similar ticket found" in one line and go on.
   - Match: show up to 3 (ID, title, status, labels, one line on what overlaps and what differs).
     Ask per [ask.md](reference/ask.md):
     - **Update `<id>`**: the next steps fill the gaps in that ticket's story, criteria and notes.
     - **Merge `<id>` into new**: the new ticket takes the old one's story, criteria, notes and
       labels, plus the new content. The old one is closed.
     - **Create new anyway**: they differ; add `Related: <id>` to Technical notes.
     - **Stop**.
   - Closed match: info only ("closed: <last comment>"); offer Create new anyway or Stop. Never reopen.
   - Match has `in-progress`: say it is being worked on; Update or Merge needs the user's explicit yes.
4. **Acceptance criteria.** Ask how it should behave in concrete scenarios, including edge and error
   cases. Rewrite the answers as Given-When-Then criteria, then show them for confirmation.
   Example: "Given the user is on the product page, When they click the heart icon, Then the item
   is added to their wishlist and the icon turns red."
   Bug: at least one criterion for the fix and one test that fails before it.
5. **Technical notes and dependencies.** Ask for blockers, integrations, other tickets, constraints
   (APIs, security rules, designs). Name each blocking open ticket as `Depends on <id>`, so
   loop-engineering ranks it right. Offer open tickets from step 1 that look related.
   Example: "Requires the new Wishlist Microservice API. Design: Figma link XYZ."
6. **INVEST check.** Check Independent, Negotiable, Valuable, Estimable, Small (one sprint, or one
   loop-engineering round), Testable. Say which letter fails and why. Too large: propose sub-tickets,
   each with its own story and criteria, and link them with `Depends on <id>` where order matters.
7. **Labels.** Propose exactly one `type:` label, exactly one `subset:` label, exactly one `story:`
   label and the component labels, from the repo's lists only. A new story needs a line in
   `AGENTS.md` first: ask the user.
   - `subset:` is who does the work: `engineering` (code changes), `design` (screens only, no code),
     `docs` (docs only), `qa` (test cases or tests for existing code), `other` (research, ops,
     anything else). Infer it from the ticket; `type:test` is usually `qa`, `type:docs` usually
     `docs`. The user confirms it with the rest in the preview.
   - Work for two subsets (screens and code): split it into one ticket per subset, the code
     ticket `Depends on` the design ticket.
8. **Preview.** Title `TICKET<NNN> - <component>: ...` (component prefix like the existing tickets,
   e.g. `CLI: ...`), max 70 chars after the number. Preview shows `TICKET<NNN>` as a placeholder.
   - New: title, body and labels for every ticket.
   - Update: old and new title and body side by side, labels to add.
   - Merge: the new ticket, plus "close `<old>` with comment `Merged into <new>`", plus the open
     tickets whose body or comments name `<old>` (they will point at a closed ticket; the user
     decides whether to edit them).
   Ask "Apply", "Edit", "Stop", per [ask.md](reference/ask.md). Edit: change what the user says, preview again.
   Stop: write nothing. Tell the user the draft lives only in this conversation; to file it later,
   ask Claude to apply it here, or run `/floatman:pm-ticket-creation <idea>` again.
9. **Write** as Claude, per the adapter. Bodies go to scratchpad files.
   - New: **next-number**, then **create** with the numbered title, body, labels and story.
     Several tickets: take a fresh **next-number** before each create, so numbers stay consecutive.
     Sub-tickets: create the ones others depend on first, so `Depends on <id>` has real IDs.
   - Update: **edit** the title (if changed) and body, **label-add** the missing labels, then
     **comment** "Updated by pm-ticket-creation: <what changed>".
   - Merge: create the new ticket as in New, then **close** `<old>` with the comment "Merged into <new>".
10. Do not **sync**. Do not pick the ticket.

## Body format

```markdown
As a <persona>, I want <action>, so that <value>.

Acceptance:
- Given <context>, When <action>, Then <result>
- ...

Technical notes:
- <constraint, integration, design link>
- Depends on <id>
- Related: <id>

Terms: (only when the interview settled new or changed terms)
- **<Term>**: <one or two sentences>. Avoid: <other names>
```

End with: what happened per ticket (created, updated, or created + `<old>` merged and closed),
its ID, title and labels, and the next step (`/floatman:loop-engineering <id>`).
