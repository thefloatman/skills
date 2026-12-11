---
name: design-audit
description: Audit a ticket's screens for accessibility (contrast, labels, keyboard, focus, touch targets, motion) and try to break them (long and empty text, errors, slow network, tiny and huge screens, double submits), on the approved design or the running app, and report findings to fix before or during build. Use when the user asks for floatman design-audit [ticket-id | url], or from loop-design. Do not use to design screens (design-ticket) or review code (eng-review).
argument-hint: "[ticket-id | url]"
---

# Design audit

Target (optional, else the ticket in the branch name): `$ARGUMENTS`

Design operations (**bold** names): [project files](reference/harness.md#project-files).
Harness capabilities (**bold**): [harness.md](reference/harness.md). Questions: [ask.md](reference/ask.md).
`design/` sits under the repo's floatman folder: [harness.md, Floatman folder](reference/harness.md#floatman-folder).

**Input:** a ticket with an approved design (`**Design:**` in its `product.md`), or the URL of
the running app.
**Leaves:** findings in `<scratchpad>/audit/<ticket or page>.md`, each with screen, problem, why it
matters and the fix; the ones the user accepts sent back to design-ticket or into the ticket's
plan. Changes no file in the repo.

## Steps

1. **What to look at.** A URL or a running app: open it (**open-browser**), at 390×844 and
   1280×800. Otherwise **export** the design and read the screens, `design/tokens.json` and
   `design/README.md`. Returns: the screens and states to audit.
2. **Accessibility** (WCAG 2.2 AA), per screen and state:
   - Text contrast 4.5:1 (3:1 for large text and UI parts), from the tokens, never by eye.
   - Every control has a visible label and a name a screen reader reads; images have alt text.
   - Keyboard: every action reachable, order follows reading order, focus always visible.
   - Touch targets at least 24×24 px (44×44 on mobile); no meaning by color alone.
   - Motion: nothing flashes more than 3 times a second; animations respect reduced motion.
3. **Try to break it**, per screen:
   - Text: very long names, no text, right-to-left, 200% zoom.
   - States: loading, empty, error, no permission, offline; a slow response; a second click on
     submit.
   - Sizes: 320 px wide, landscape, a very wide screen.
   - Data: one item, a thousand items, special characters.
   A state the design does not show is a finding.
4. **Report.** Write the findings file, worst first: `blocker` (someone cannot use it), `major`,
   `minor`. Ask the user per ask.md which to fix (several allowed).
5. **Hand back.** Picked findings on a design not built yet: `floatman:design-ticket` with them.
   On a built screen: add them to the ticket's plan, or offer `floatman:pm-ticket-creation` for
   each as a bug.

End with: findings per level, the ones picked, and where they went.
