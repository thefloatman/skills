---
name: design-ticket
description: Design the screens of a ticket in the repo's OpenPencil file (design/<name>.op), on its tokens and components, have them approved in Plannotator, then link the page in the ticket's product spec. Use for /floatman:design-ticket [ticket-id], or from ticket-plan when a ticket has the design label and no linked design. Do not use for tickets without UI changes.
argument-hint: "[ticket-id]"
---

# Design ticket

Ticket ID (optional, else from the branch name): `$ARGUMENTS`

Ticket operations (**bold** names): [../ticket-pick/reference/tickets.md](../ticket-pick/reference/tickets.md).
`docs/` and `design/` sit under the repo's floatman folder: [tickets.md, Floatman folder](../ticket-pick/reference/tickets.md#floatman-folder).

**Input:** a ticket with the `design` label or a UI change, and its spec folder
`docs/specs/TICKET<NNN>-<id>-<slug>/`.
**Leaves:** an approved page `Ticket / TICKET<NNN> <id> <slug>` in `design/<name>.op`, linked as
`**Design:**` in `product.md` and on the ticket. No product code changes.

**Local only.** Designs live in the repo's `.op` file. Never use the Artifact tool, Claude Design, or
`/design-sync`, and never upload a design anywhere. Plannotator runs on 127.0.0.1, so its review stays local.

## Steps

1. **Read.** The ticket and its comments, `product.md` (user flows, requirements), `design/README.md`
   (brand guide, `.op` pages and rules), `design/tokens.json`. Load the `openpencil-skill:openpencil-design` skill.
   - No `product.md`: ask the user for the screens and flows, or stop.
   - No `design/*.op`: tell the user to run `/floatman:design-init` and stop.
   - `op status` fails: tell the user to start OpenPencil (`op start --file design/<name>.op`) and stop.
2. **Design.** Read the design with `op read_nodes` and `op get_screenshot`, never by reading the
   `.op` file. On page `Ticket / TICKET<NNN> <id> <slug>` (create it if missing):
   - One top-level frame per screen or state the spec names (loading, empty, error), named
     `<flow> / <state>`. Web and mobile where both apply (mobile 390×844).
   - Copies of the `Components` page components and the file's token variables, not look-alikes or raw hex.
   - Follow the brand guide: voice, casing, colors, what the product is NOT. Text contrast 4.5:1.
3. **Review.** Run `floatman:design-review` on the page. `changes requested`: edit the page per the
   feedback and run it again. Only `approved` goes on to step 4.
4. **Link** after approval:
   - Add `**Design:** design/<name>.op, page \`Ticket / TICKET<NNN> <id> <slug>\`` under `**Related:**` in `product.md`.
   - As Claude: **comment** "Design: design/<name>.op, page Ticket / TICKET<NNN> <id> <slug>" on the ticket.
   - A new reusable component: add it to the `Components` page and say so in `design/README.md`.
   - Clear the `Scratch` page. Save the file.
   - Stage only the files this skill created or edited. Called from ticket-plan or ticket-implement:
     return to it. Otherwise run `floatman:commit` (it asks yes or no).

End with: page name, frame list, review outcome, files edited, components added.
