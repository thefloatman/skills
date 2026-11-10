---
name: design-ticket
description: Design the screens of a git-bug ticket as Claude Design artifacts on the repo's design system, then link the approved design in the ticket's product spec. Use for /floatman:design-ticket [ticket-id], or from ticket-plan when a ticket has the design label and no linked design. Do not use for tickets without UI changes.
argument-hint: "[ticket-id]"
---

# Design ticket

Ticket ID (optional, else from the branch name): `$ARGUMENTS`

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** a ticket with the `design` label or a UI change, and its spec folder
`docs/specs/<id>-<slug>/`.
**Leaves:** an approved design linked as `**Design:** <url>` in `product.md` and on the ticket.
No code changes.

## Steps

1. **Read.** The ticket and its comments, `product.md` (user flows, requirements),
   `design/README.md` and its `Design system:` URL.
   - No `product.md`: ask the user for the screens and flows, or stop.
   - No design-system URL: tell the user to run `/floatman:design-init` and stop.
2. **Design.** Artifact tool `action: "quickstart"`, `intent: "design"`, `design_systems: false`.
   Read the design-system URL, then create one Design artifact per screen or flow the spec names.
   Follow the brand guide: voice, casing, colors, what the product is NOT.
3. **Iterate.** Show the links. The user reviews in Claude; apply their changes to the same artifacts.
   Wait for an explicit approval.
4. **Link** after approval:
   - Add `**Design:** <url>` (one per artifact) under `**Related:**` in `product.md`.
   - As the Claude identity: `GB bug comment new <id> -m "Design: <url>" --non-interactive`.
     Switch identity back.
   - New reusable components: add them to `design/components/<Name>/`, then suggest `/design-sync`.
   - Stage only the files this skill edited. Called from ticket-plan: return to it. Otherwise ask
     the user to run `/floatman:commit`.

End with: artifact links, files edited, components added.
