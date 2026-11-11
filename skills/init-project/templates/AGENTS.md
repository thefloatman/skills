# AGENTS.md - {{project}}

## Repo Layout

```
AGENTS.md              this file: workflow rules
docs/DR/               decision records
docs/specs/            product and tech specs, one folder per ticket
design/                brand guide, tokens, components (Claude design system source)
scripts/               repo tooling (scripts/gb: git-bug wrapper)
codebase/<component>/  the code; each component has its own AGENTS.md
.logs/                 Claude session logs (gitignored)
```

Components: {{components}}. Build, lint and test commands live in `codebase/<component>/AGENTS.md`.
Workflow folders stay at the root; code goes only under `codebase/`.

## Task Tracking (git-bug)
- All tasks live in git-bug. Claude acts as identity `claude` (`claude@anthropic.com`).
- Run git-bug through `scripts/gb` (same arguments, e.g. `scripts/gb bug`). Plain `git-bug`
  fails in worktrees: `core.repositoryformatversion does not support extension: worktreeconfig`.
- Switch identity before creating or editing tickets: `scripts/gb user adopt {{claude_id}}`,
  then switch back to the user's identity when done: `scripts/gb user adopt {{user_id}}`.
- List: `scripts/gb bug`. New: `scripts/gb bug new -t ... -m ... --non-interactive`.
- Reference the ticket ID in the commit body.
- Every ticket has exactly one `type:` label (`type:feature`, `type:bug`, ...), plus component
  labels ({{components}}, `design`, `adr`).
- Every open ticket has exactly one `story:` label that groups it by epic: {{stories}}.
  New story: add it here first.

## Branch Naming
- Format: `<type>/<ticket-id>-<short-slug>`, lowercase, slug is 2–4 kebab-case words.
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
- Tickets go pick → plan → implement → review → ship: `/floatman:ticket-loop`.

## Commits by Claude
- Claude commits only through `/floatman:commit` (adds AI audit trailers).
- That skill is user-invoked: Claude stages files, then asks the user to run it.
- Never plain `git commit`, never `--no-verify`.

## Session Logs
- Each Claude session writes `.logs/<date>-<session-id>.md`: tickets touched,
  tools invoked, summary. `.logs/` is gitignored.

## Documentation

### Decision Records (`docs/DR/`)
- One file per decision, one page, readable in under 10 minutes.
- File name: `YYYYMMDD-<KIND><NNN>-<short-slug>.md`. `<NNN>` counts up per kind.

  | Kind | Covers |
  |------|--------|
  | `ADR` | Architecture, tech stack, testing, infra |
  | `PDR` | Product: direction, feature scope, ROI |
  | `DDR` | UI/UX: user flows, interaction patterns, design system rules |
  | `EDR` | Data: tracking schemas, pipelines, governance, privacy |
  | `SDR` | Security: auth, secrets, threat model, access control, dependency risk |

- Start from `docs/DR/TEMPLATE.md`: metadata, Context, Options (pros/cons), Outcome,
  Consequences.
- Link related DRs and git-bug tickets in `Related:`. Never rewrite an accepted DR: write a
  new one and mark the old one `Superseded by <KIND><NNN>`.

### Specs (`docs/specs/`)
- One folder per git-bug ticket: `docs/specs/<ticket-id>-<short-slug>/`, where `<ticket-id>`
  is the 7-char git-bug ID and the slug matches the branch slug (e.g. `64bcf26-list-jobs/`).
- Each folder holds `product.md` (what and why) and/or `tech.md` (how).
- Start from `docs/specs/TEMPLATE-product.md` and `docs/specs/TEMPLATE-tech.md`.
- Link the spec folder in the git-bug ticket. Major technology choices go in a DR; the tech
  spec links it.

## Design
- `design/README.md` is the brand guide: concept, voice, visual foundations. Read it before UI work.
- Design system: `design/` (local). View: `python3 design/serve.py --open` (design-system page and mockup list).
  Mockups: `design/mockups/<ticket-id>-<slug>/`. Never upload designs to Claude.
- Set up `design/` with `/floatman:design-init`. UI tickets get their screens designed with
  `floatman:design-ticket` before planning; the approved design is linked as `**Design:**` in
  the ticket's `product.md`.
