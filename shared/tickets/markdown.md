# Markdown adapter

Operations and concepts: [tickets.md](tickets.md). `Ticket platform: markdown`.

Tickets are Markdown files in the repo: `docs/tickets/` under the floatman folder. No tools, no
accounts; tickets travel with git like any other file. Cheapest in tokens: lists read only the
front matter.

## File
`docs/tickets/TICKET<NNN>-<id>-<slug>.md`:

```markdown
---
id: 3f9a1c2
title: TICKET007 - website: List jobs
status: open
labels: [type:feature, subset:engineering, story:jobs, website]
created: 2026-12-08
---
<body>

## Comments

### 2026-12-08 claude
<text>
```

## Concepts
- ID: 7 lowercase hex characters, made at **create** with `openssl rand -hex 4 | cut -c1-7`
  (`python3 -c "import secrets; print(secrets.token_hex(4)[:7])"` without openssl). Unique among the files.
- `type:`, `subset:`, `story:`, components, `in-progress`, `blocked`: entries in `labels`.
- Open / closed: `status: open` / `status: closed`.

## Operations

| Operation | How |
|---|---|
| **list-open** | `grep -l '^status: open' docs/tickets/*.md`, then the front matter of each (`head -n 8`), oldest `created` first. |
| **list-closed** | Same with `status: closed`, newest first; at most 100. |
| **show** | The file whose name contains `-<id>-` (`ls docs/tickets/*-<id>-*.md`). |
| **comments** | The `## Comments` section of that file. |
| **next-number** | `grep -h '^title: TICKET' docs/tickets/*.md`, max of `TICKET(\d+)`, plus 1. |
| **create** | Write the file above; body from the body file; `## Comments` empty. Then stage it. |
| **edit** | Change `title` (rename the file if the slug changes, with `git mv`) and/or the body. |
| **comment** | Append `### <YYYY-MM-DD> <author>` and the text under `## Comments`. |
| **label-add** / **label-rm** | Edit the `labels` list. |
| **start** | **label-add** `in-progress`. |
| **close** | **comment**, **label-rm** `in-progress`, `status: closed`. |
| **sync** | Nothing: ticket files are pushed with the branch. |

Ticket writes are file changes: they are committed through `floatman:commit` with the work they
belong to. **create** outside a ticket branch: commit it on its own (asks yes or no), so other
branches see the ticket. **start** and **close** on a ticket branch reach `main` when it ships.

## As Claude
No identity switch. Comments Claude writes use the author `claude`; the commit trailers record
the rest.

## Setup (pm-init-project)
- Create `docs/tickets/` with a `.gitkeep`.
- Never create tickets during setup.

## AGENTS.md block
pm-init-project writes this under `## Task Tracking`:

```markdown
Ticket platform: markdown

- Tickets are Markdown files in `{{fm}}docs/tickets/`, named `TICKET<NNN>-<id>-<slug>.md`, with
  front matter `id`, `title`, `status` (open, closed), `labels`, `created`, and comments under
  `## Comments`.
- `type:`, `subset:`, `story:` and component values are entries in `labels`.
- Ticket files are committed with the work they belong to; a new ticket outside a ticket branch
  is committed on its own.
```
