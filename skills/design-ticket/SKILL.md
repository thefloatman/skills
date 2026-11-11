---
name: design-ticket
description: Design the screens of a git-bug ticket as static HTML mockups in the repo's design/ folder, on its local design system, then link the approved mockups in the ticket's product spec. Use for /floatman:design-ticket [ticket-id], or from ticket-plan when a ticket has the design label and no linked design. Do not use for tickets without UI changes.
argument-hint: "[ticket-id]"
---

# Design ticket

Ticket ID (optional, else from the branch name): `$ARGUMENTS`

Commands and identity switching: [../ticket-pick/reference/git-bug.md](../ticket-pick/reference/git-bug.md).

**Input:** a ticket with the `design` label or a UI change, and its spec folder
`docs/specs/<id>-<slug>/`.
**Leaves:** approved mockups in `design/mockups/<id>-<slug>/`, linked as `**Design:**` in `product.md`
and on the ticket. No product code changes.

**Local only.** Designs live as files in the repo. Never use the Artifact tool, Claude Design, or
`/design-sync`, and never upload a design anywhere.

## Steps

1. **Read.** The ticket and its comments, `product.md` (user flows, requirements), `design/README.md`
   (brand guide), `design/tokens.css`, `design/components/bundle.css`, the previews of the components
   you will use (`design/components/<Name>/preview.html`) and the surface's `design/ui_kits/<surface>/`.
   - No `product.md`: ask the user for the screens and flows, or stop.
   - No `design/tokens.css`: tell the user to run `/floatman:design-init` and stop.
2. **Design.** Write static HTML under `design/mockups/<id>-<slug>/`:
   - `index.html`: title, two or three lines of design notes, a link to each page.
   - Every page starts with back links: `Design system` (`../../?page=screens`, the design-system page that lists the mockups) and,
     on screen pages, `All screens` (`index.html`).
   - One `<flow>.html` per screen or flow the spec names, all its states on the page (loading, empty,
     error), web and mobile side by side where both apply (mobile in a 390×844 frame).
   - Link `../../tokens.css` and `../../components/bundle.css`; use the component classes, not
     look-alikes. Icons: Lucide `0.469.0` from unpkg, as the UI kits do. Mockup-only styles go in
     `mockup.css` in the same folder.
   - Follow the brand guide: voice, casing, colors, what the product is NOT. Real `<button>`, `<label>`,
     `aria-label` on icon-only buttons; text contrast 4.5:1.
3. **Review.** Run `floatman:design-review` on `design/mockups/<id>-<slug>/`: it serves the mockups
   locally, opens them in the browser and asks for a verdict. `changes requested`: apply the feedback
   to the same files and run it again. Only `approved` goes on to step 4.
4. **Link** after approval:
   - Add `**Design:** design/mockups/<id>-<slug>/` under `**Related:**` in `product.md`.
   - As the Claude identity: `GB bug comment new <id> -m "Design: design/mockups/<id>-<slug>/" --non-interactive`.
     Switch identity back.
   - A new reusable component: `design/components/<Name>/README.md` and `preview.html`, its CSS
     moved from `mockup.css` into `design/components/bundle.css`.
   - Stage only the files this skill created or edited. Called from ticket-plan or ticket-implement:
     return to it. Otherwise ask the user to run `/floatman:commit`.

End with: mockup folder, page list, review outcome, files edited, components added.
