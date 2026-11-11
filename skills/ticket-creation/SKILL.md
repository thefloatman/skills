---
name: ticket-creation
description: Create a developer-ready git-bug ticket through a step-by-step interview - user story, duplicate check, Given-When-Then acceptance criteria, dependencies, INVEST check - then file it with the repo's labels, or update or merge a matching ticket. Use for /floatman:ticket-creation [idea]. Do not use to pick or plan a ticket.
argument-hint: "[feature or problem]"
---

# Ticket creation

Idea (optional): `$ARGUMENTS`

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** a git repo with git-bug. Optional one-line idea.
**Leaves:** one or more new open tickets, or an updated ticket, or a new ticket plus the merged one
closed. Each ticket has a `type:` label, a `story:` label and component labels. No code or file changes.

Act as an Agile coach. One stage at a time: ask, wait for the answer, then go on. Never ask all
questions at once. Every question comes with one concrete example. Take examples from the repo's
own domain (`README.md`, open tickets); none fits: use the e-commerce example given in the stage.

## Steps

1. Read the repo's `AGENTS.md` / `CLAUDE.md`: allowed `type:`, `story:` and component labels, and
   rules for specs or DRs. Its rules override this skill. List open tickets
   (`GB bug status:open --by creation -f json`) for dependencies.
2. **Core goal and persona.** No idea given: ask what feature or problem to address. Shape it into
   "As a [persona], I want [action], so that [value]."
   Example: "As a returning shopper, I want to save items to a wishlist, so that I can buy them
   later without searching again."
   A bug instead of a feature: ask for steps, actual and expected behavior instead of a story.
3. **Duplicate check.** Compare the goal, persona and draft title with all tickets
   (`GB bug status:open -f json` and `GB bug status:closed -f json`). Same component and an
   overlapping title or goal first; read the likely ones in full (`GB bug show <id>`, `GB bug comment <id>`).
   - No match: say "No similar ticket found" in one line and go on.
   - Match: show up to 3 (ID, title, status, labels, one line on what overlaps and what differs).
     Ask with AskUserQuestion:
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
   ticket-loop ranks it right. Offer open tickets from step 1 that look related.
   Example: "Requires the new Wishlist Microservice API. Design: Figma link XYZ."
6. **INVEST check.** Check Independent, Negotiable, Valuable, Estimable, Small (one sprint, or one
   ticket-loop round), Testable. Say which letter fails and why. Too large: propose sub-tickets,
   each with its own story and criteria, and link them with `Depends on <id>` where order matters.
7. **Labels.** Propose exactly one `type:` label, exactly one `story:` label and the component labels,
   from the repo's lists only. A new story needs a line in `AGENTS.md` first: ask the user.
8. **Preview.** Title max 70 chars, with a component prefix like the existing tickets (e.g. `CLI: ...`).
   - New: title, body and labels for every ticket.
   - Update: old and new title and body side by side, labels to add.
   - Merge: the new ticket, plus "close `<old>` with comment `Merged into <new>`", plus the open
     tickets whose body or comments name `<old>` (they will point at a closed ticket; the user
     decides whether to edit them).
   Ask with AskUserQuestion: "Apply", "Edit", "Stop". Edit: change what the user says, preview again.
9. **Write** as the Claude identity, then switch back (also after an error). Bodies go to scratchpad files.
   - New: the file's first line is the title, then a blank line, then the body
     (`bug new -F` takes the title from line 1 and ignores `-t`):
     `GB bug new -F <file> --non-interactive`, then `GB bug label new <id> <label> ...`.
     Sub-tickets: create the ones others depend on first, so `Depends on <id>` has real IDs.
   - Update: `GB bug title edit <id> -t "<title>" --non-interactive` if the title changed;
     `GB bug comment edit <comment-id> -F <file> --non-interactive` with the `#0` comment ID from
     `GB bug show <id>`; `GB bug label new <id> <label> ...` for missing labels;
     `GB bug comment new <id> -m "Updated by ticket-creation: <what changed>" --non-interactive`.
   - Merge: create the new ticket as in New, then
     `GB bug comment new <old> -m "Merged into <new>" --non-interactive` and `GB bug status close <old>`.
10. Do not push. Do not pick the ticket.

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
```

End with: what happened per ticket (created, updated, or created + `<old>` merged and closed),
its ID, title and labels, and the next step (`/floatman:ticket-loop <id>`).
