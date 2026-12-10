---
name: docs-visuals
description: Add or update Mermaid diagrams in docs - specs, decision records, ticket plans, research summaries - so a reader learns the project without the code, then check every diagram renders. Use when the user asks for floatman docs-visuals [files...], or from pm-ticket-plan, pm-ticket-research, eng-implement and docs-review. Do not use for UI design (design-ticket) or images.
argument-hint: "[files or folders...]"
---

# Doc visuals

Targets (optional, else the docs this conversation wrote or changed): `$ARGUMENTS`

Docs exist so someone can learn the project without reading the code or the git history. A
diagram teaches the shape faster than prose: every doc gets at least one, and the prose explains
the diagram.

`docs/` and `design/` sit under the repo's floatman folder:
[tickets.md, Floatman folder](../pm-ticket-pick/reference/tickets.md#floatman-folder).

**Input:** files, folders or globs (`docs/DR/*.md`, a spec folder, a plan file, a research file).
None given and none written in this conversation: ask which files, or stop.
**Leaves:** each doc with at least one Mermaid diagram that renders, or a one-line reason why none
fits. Nothing staged or committed.

**Code-based only.** Diagrams are fenced ```` ```mermaid ```` blocks. Never export, embed or link
images or screenshots. UI is shown by the `**Design:**` link to the design, never pictures.

## Which diagram

| Doc | Where | Diagram |
|-----|-------|---------|
| `product.md` | User Flows | `flowchart` of the user flow: screens and states as nodes, user actions as edge labels. UI ticket: the `**Design:**` link under `**Related:**`, in the form the design tool's **link** gives ([design-tools.md](../design-init/reference/design-tools.md)) |
| `tech.md` | Design | `flowchart` of the components touched and how they connect; plus `sequenceDiagram` for a request or data flow across components |
| `tech.md` | where it applies | `stateDiagram-v2` for a state machine (job, upload, screen states); `erDiagram` for a schema change |
| DR | Context, Outcome | current structure in Context, chosen structure in Outcome. Options differ in shape: one small diagram per option |
| ticket plan | top of Approach | "to be": the files and components the change touches, and the flow between them |
| research summary | Relevant code | "as is": the code path the ticket touches today, so the plan can draw "to be" against it |

## Conventions

- At most about 15 nodes per diagram. More: split by flow or by layer.
- Labels are real names: components, screens, files, functions, endpoints. No `Service A`.
- One caption line in italics right under each diagram: what it shows and what to notice.
- Changed or new nodes (plan, tech spec): one shared `classDef changed stroke-width:3px` and `:::changed`.
  No colors: diagrams must read in light and dark themes.
- Quote labels with special characters: `A["build_summary_prompt()"]`.
- No diagram fits (pure config, typo, dependency bump): one line in the doc saying why.
- **Accepted DR:** additive only. Add diagrams of what it already says; never change the decision text.
  Superseded DR: the diagram shows the decision as made; caption ends `Superseded by <KIND><NNN>.`

## Steps

1. **List** the target docs. Skip any that already have a diagram that matches the code, unless
   called to update it.
2. **Read** each doc, then the code it describes (`file:line` you can cite). The shipped code wins
   over the doc text: a drift gets one line under the diagram (`Note: the code now ...`). Never
   rewrite requirements, acceptance criteria or decisions.
3. **Write** the diagrams from the table above into the named section, per the conventions.
   UI doc without a `**Design:**` link: find the ticket's design (the design tool's **link** form,
   else `git log -S "TICKET<NNN>" -- design/`) and add the link; none found: say so.
4. **Check** every changed doc renders. Write each to a scratchpad copy, then:
   `npx -y @mermaid-js/mermaid-cli@11.17.1 -i <scratchpad>/docs-visuals/<doc>.md -o <scratchpad>/docs-visuals/out/<doc>.md`
   Exit code 1 means a parse error: fix the diagram and run it again.
   `Could not find chrome-headless-shell`: set `PUPPETEER_EXECUTABLE_PATH` to the installed Chrome
   (macOS: `/Applications/Google Chrome.app/Contents/MacOS/Google Chrome`) and run it again.
   Still fails (offline, no Chrome): say so in the result; never report diagrams as checked when
   they were not.
5. **Return** one line per doc: diagrams added or updated, drift notes, and the check result.
   Called from another skill: return to it.

End with: docs changed, diagrams per doc, render check pass/fail, drift notes.
