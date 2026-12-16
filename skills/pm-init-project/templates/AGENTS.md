# AGENTS.md - {{project}}

## Repo Layout

Floatman folder: {{fm_dir}}
Floatman version: {{version}}
Flow: {{flow}}

```
AGENTS.md                    this file: workflow rules
{{fm}}docs/GLOSSARY.md       the project's own terms
{{fm}}docs/floatman/         ticket and design files the floatman skills read
{{fm}}docs/DR/               decision records
{{fm}}docs/specs/            product and tech specs, one folder per ticket
{{fm}}docs/qa/               test repository: test cases per feature and user flow
{{fm}}design/                brand guide, tokens, components
{{fm}}.logs/                 Claude session logs (gitignored)
scripts/                     repo tooling (scripts/gb: git-bug wrapper, git-bug repos only)
```

The floatman skills read `docs/`, `design/` and `.logs/` under the floatman folder above.
Components: {{components}}. Code layout is the project's own; note each component's folder and its
build, lint and test commands below.

| Component | Folder | Test command |
|-----------|--------|--------------|

## Task Tracking
{{ticket_platform_block}}

- All tasks live on the ticket platform above. The floatman ticket skills read the
  `Ticket platform:` line to pick their adapter.
- Every ticket has a running number, like DRs: title `TICKET<NNN> - <component>: <title>`. One
  counter for the project; next number is the highest `TICKET<NNN>` in any title plus 1, never reused.
- Reference the ticket in the commit body: `Ticket: TICKET<NNN> (<ticket-id>)`.
- Every ticket has exactly one `type:` label (`type:feature`, `type:bug`, ...), plus component
  labels ({{components}}, `design`, `adr`).
- Every ticket has exactly one `subset:` label, who does the work: `engineering`, `design`, `docs`,
  `qa` or `other`. `/floatman:flow <ticket>` runs that subset.
- Every open ticket has exactly one `story:` (a label, or the parent epic on Jira) that groups it by epic: {{stories}}.
  New story: add it here first.

## Branch Naming
- Format: `<type>/TICKET<NNN>-<ticket-id>-<short-slug>`, lowercase except `TICKET<NNN>` and the
  ticket ID (kept as the platform writes it), slug is 2–4 kebab-case words.
- `<type>` is the ticket's `type:` label:

  | type | use for |
  |------|---------|
  | `feature` | new behavior |
  | `bug` | fix of wrong behavior |
  | `refactor` | restructure, no behavior change |
  | `test` | tests only |
  | `docs` | docs, ADRs |
  | `chore` | tooling, hooks, deps, config |

- Example: `feature/64bcf26-list-jobs`.
- No ticket (tiny change only): `<type>/<short-slug>`.

## Workflow
- Tickets go pick → research → plan → implement → review → ship: `/floatman:loop-engineering`.
- Test cases and test automation for a ticket or feature: `/floatman:loop-qa`.

## Commits by Claude
- Claude commits only through `/floatman:commit` (adds AI audit trailers).
- Claude stages files, then runs it; it asks the user yes or no before committing.
- Never plain `git commit`, never `--no-verify`.

## Session Logs
- Each Claude session writes `{{fm}}.logs/<date>-<session-id>.md`: tickets touched,
  tools invoked, summary. It is gitignored.

## AI Session Logs
- `/floatman:commit` stores the session transcript of each commit as a git note on
  `refs/notes/ai-logs`: user and assistant messages, tool calls, tool results cut to 300 chars.
- No thinking, no PII: secrets, home and repo paths, user name, email, host and IPs are scrubbed.
- Normal clones and fetches skip notes, so they add nothing to the checkout.
- Read: `git notes --ref=ai-logs show <sha>`.
- Once per clone: `git fetch origin refs/notes/ai-logs:refs/notes/ai-logs` and
  `git config notes.rewriteRef refs/notes/ai-logs`.
- `/floatman:eng-ship` carries the notes of squashed commits and pushes `refs/notes/ai-logs`.

## Documentation

Docs are for learning the project without the code. Specs, DRs and plans carry at least one
Mermaid diagram; UI links the design page, no screenshots. Add or fix diagrams with
`/floatman:docs-visuals`.
- `{{fm}}docs/GLOSSARY.md` holds the project's own terms. Code, specs, tickets and test cases use
  them. Grill an idea and settle terms with `/floatman:pm-grill`.

### Decision Records (`{{fm}}docs/DR/`)
- One file per decision, one page, readable in under 10 minutes.
- Write one only when the decision is hard to reverse, surprising without context, and a real
  trade-off; otherwise skip it.
- File name: `YYYYMMDD-<KIND><NNN>-<short-slug>.md`. `<NNN>` counts up per kind.

  | Kind | Covers |
  |------|--------|
  | `ADR` | Architecture, tech stack, infra |
  | `PDR` | Product: direction, feature scope, ROI |
  | `DDR` | UI/UX: user flows, interaction patterns, design system rules |
  | `EDR` | Data: tracking schemas, pipelines, governance, privacy |
  | `SDR` | Security: auth, secrets, threat model, access control, dependency risk |
  | `QDR` | Quality: test strategy and levels, test tools and data, manual vs automated, merge and release gates, flaky test and bug policy |

- Start from `{{fm}}docs/DR/TEMPLATE.md`: metadata, Context, Options (pros/cons), Outcome,
  Consequences.
- Link related DRs and tickets in `Related:`. Never rewrite an accepted DR: write a
  new one and mark the old one `Superseded by <KIND><NNN>`. Adding a diagram of what the DR
  already says is not a rewrite.

### Specs (`{{fm}}docs/specs/`)
- A story's spec, before it is split into tickets: `{{fm}}docs/specs/<story>/` (`/floatman:pm-spec`).
  Its tickets link it.
- One folder per ticket: `{{fm}}docs/specs/TICKET<NNN>-<ticket-id>-<short-slug>/`, where `<ticket-id>`
  is the ticket ID as the platform writes it and the slug matches the branch slug
  (e.g. `TICKET007-64bcf26-list-jobs/` on git-bug or Markdown, `TICKET007-PROJ-42-list-jobs/` on Jira).
- Each folder holds `product.md` (what and why) and/or `tech.md` (how).
- Start from `{{fm}}docs/specs/TEMPLATE-product.md` and `{{fm}}docs/specs/TEMPLATE-tech.md`.
- Link the spec folder in the ticket. Major technology choices go in a DR; the tech
  spec links it.

## Quality Assurance

- `{{fm}}docs/qa/` is the test repository: the source of truth for manual testing and test
  automation. Rules and the feature index: `{{fm}}docs/qa/README.md`.
- Every ticket updates its cases there (pm-ticket-plan runs `floatman:qa-test-cases`); every test
  that automates a case is named after its case ID.

| Level | Command | Framework |
|-------|---------|-----------|
| unit | | |
| integration | | |
| e2e | | |

## Design
- `{{fm}}design/README.md` is the brand guide: concept, voice, visual foundations. Read it before UI work.
- Tokens: `{{fm}}design/tokens.json`, the source every design tool uses. Never copy designs
  outside the chosen design tool.
- UI tickets get their screens designed with `floatman:design-ticket` before planning; the approved
  design is linked as `**Design:**` in the ticket's `product.md`. Set up or change the design tool
  with `/floatman:design-init`.

{{design_tool_block}}
