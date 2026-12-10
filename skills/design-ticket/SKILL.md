---
name: design-ticket
description: Design the screens of a ticket with the repo's design tool (code, Markdown wireframes, HTML mockups, or OpenPencil, Figma, Penpot through MCP), on its tokens and components, have them approved, then link the design in the ticket's product spec. Use when the user asks for floatman design-ticket [ticket-id], or from pm-ticket-plan when a ticket has the design label and no linked design. Do not use for tickets without UI changes.
argument-hint: "[ticket-id]"
---

# Design ticket

Ticket ID (optional, else from the branch name): `$ARGUMENTS`

Ticket operations (**bold** names): [../pm-ticket-pick/reference/tickets.md](../pm-ticket-pick/reference/tickets.md).
Design tool and its operations (**bold** names): [../design-init/reference/design-tools.md](../design-init/reference/design-tools.md).
`docs/` and `design/` sit under the repo's floatman folder: [tickets.md, Floatman folder](../pm-ticket-pick/reference/tickets.md#floatman-folder).

**Input:** a ticket with the `design` label or a UI change, and its spec folder
`docs/specs/TICKET<NNN>-<id>-<slug>/`.
**Leaves:** an approved design, linked as `**Design:**` in `product.md` and on the ticket. No
product code changes.

## Steps

1. **Read.** The ticket and its comments, `product.md` (user flows, requirements), `design/README.md`
   (brand guide), `design/tokens.json`, and the repo's design tool driver.
   - No `product.md`: ask the user for the screens and flows, or stop.
   - Tool `none`, or no tool set: say so (run `/floatman:design-init`) and stop.
   - Run **ready**. It fails: say what it said and stop.
2. **Design.** Run **design**, following the rules in design-tools.md.
3. **Review.** **export** gives nothing to review (code, markdown): called from pm-ticket-plan, skip
   this step (its doc review covers `product.md`); called alone, run `floatman:docs-review` on
   `product.md`. Otherwise run `floatman:design-review` on the ticket. `changes requested`: change
   the design per the feedback and review again. Only `approved` goes on to step 4.
4. **Link** after approval:
   - Add the **link** value under `**Related:**` in `product.md`.
   - As Claude: **comment** "Design: <link value>" on the ticket.
   - A new reusable component: add it where the driver keeps components, and say so in `design/README.md`.
   - Stage only the files this skill created or edited. Called from pm-ticket-plan or eng-implement:
     return to it. Otherwise run `floatman:commit` (it asks yes or no).

End with: design tool, link, screen list, review outcome, files edited, components added.
