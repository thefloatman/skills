# Ticket operations for the ticket skills

The ticket skills name the operations below. The repo's platform adapter says how to run each one.

## Which platform
- Repo `AGENTS.md`, section `## Task Tracking`, line `Ticket platform: <name>`.
- No such line: `git-bug` (repos set up before the line existed).
- Adapters: `markdown` -> [markdown.md](markdown.md), `git-bug` -> [git-bug.md](git-bug.md),
  `jira` -> [jira.md](jira.md), `trello` -> [trello.md](trello.md).
- A line `Ticket adapter: <path>` (a repo file) wins over the list: the repo's own adapter, for a
  platform floatman does not cover. It maps the same concepts and operations.
- Any other value with no `Ticket adapter:` line: say the platform is not supported yet and stop.
- Read only the repo's adapter, before the first ticket operation in a session. Its setup steps come first.

## Menu
pm-init-project and pm-upgrade-project ask with this menu, in this order: cheapest in tokens first.
Name the cost and what each needs; never mark one as recommended. The user picks.

| Option | `Ticket platform:` | Tokens per operation | Needs |
|---|---|---|---|
| A. Markdown files in the repo | `markdown` | Lowest: `grep` and short files | Nothing |
| B. git-bug | `git-bug` | Low: compact CLI output | `git-bug` installed |
| C. Jira | `jira` | High: MCP tool schemas and large JSON per issue | The claude.ai Atlassian connector |
| D. Trello | `trello` | High: MCP tool schemas and large JSON per card | A Trello MCP server |

With options C and D, always say: "External trackers may not be 100% compatible with the floatman
flow, especially with custom workflows, fields or MCP servers other than the ones named here. If
something does not fit, raise an issue at https://github.com/thefloatman/floatman-skills/issues,
or write your own adapter (start from the plugin's `skills/pm-ticket-pick/reference/jira.md`, keep it
in the repo and set `Ticket adapter: <path>` in `AGENTS.md`)."

## Floatman folder
- Repo `AGENTS.md`, section `## Repo Layout`, line `Floatman folder: <dir>`: `.` (repo root),
  `floatman` or `.floatman`. Set by pm-init-project.
- No such line: `.` (repos set up before the line existed).
- The skills write `docs/`, `design/` and `.logs/` short. Each one means `<dir>/docs/`,
  `<dir>/design/`, `<dir>/.logs/`. `AGENTS.md` and `scripts/gb` stay at the repo root.
- Code lives wherever the repo keeps it. No skill moves code.

## Concepts
Skills speak in these terms. The adapter maps each one to the platform.

| Concept | Meaning |
|---|---|
| ID | The platform's ticket ID, used as-is in branch names, spec folders and commit bodies. |
| Number | `TICKET<NNN>`: a running number per project, zero-padded to 3 digits, like DR numbers. It starts every title: `TICKET<NNN> - <component>: <title>`. Assigned once at **create**, never reused. Goes before the ID in branch names, spec folders and design pages. |
| `type:` | Exactly one per ticket: `feature`, `bug`, `refactor`, `test`, `docs`, `chore`. Picks the branch prefix. |
| `subset:` | Exactly one per ticket: `engineering`, `design`, `docs`, `qa`, `other`. Who does the work; flow runs that subset on the ticket. |
| `story:` | Exactly one per open ticket: the epic it belongs to. Listed in `AGENTS.md`. |
| components | Labels from `AGENTS.md`, plus `design` and `adr`. |
| `in-progress` | Someone works on it. Set by pm-ticket-pick (**start**), cleared by eng-ship (**close**). |
| `blocked` | Skip when picking or recommending. |
| `Depends on <id>` | A line in the body's Technical notes. Portable; ranking reads it from the body. |

## Operations

| Operation | Input | Result |
|---|---|---|
| **list-open** | - | Open tickets, oldest first: ID, title, labels, `type:`, `story:`, `in-progress`, `blocked`, created. |
| **list-closed** | - | Closed tickets, newest first: ID, title, labels, last comment if cheap. |
| **show** | ID | Title, body, labels, status, `story:`. Not found: say so. |
| **comments** | ID | All comments, oldest first. |
| **next-number** | - | Highest `TICKET(\d{3,})` at the start of any title, open or closed, plus 1 (`TICKET001` when none). Run right before **create**, not at preview. |
| **create** | title (with its number), body file, labels, `story:` | New ticket ID. |
| **edit** | ID, new title and/or body file | Ticket updated. |
| **comment** | ID, text or file | Comment added. |
| **label-add** / **label-rm** | ID, labels | Labels changed. |
| **start** | ID | Ticket marked `in-progress`. |
| **close** | ID, closing comment | Comment added, `in-progress` cleared, ticket closed. |
| **sync** | remote | Local ticket data published. No-op for server platforms. |

Every write (create, edit, comment, label-add, label-rm, start, close) runs **as Claude**, the way the
adapter says, and the user's own identity is restored afterwards, even after an error.

## Branch name
Repo `AGENTS.md` / `CLAUDE.md` rule wins (e.g. `<type>/TICKET<NNN>-<id>-<slug>` from the `type:` label).
No repo rule: `ticket/TICKET<NNN>-<id>-<slug>`. Slug: 2-4 lowercase kebab-case words from the title.
The ID keeps the platform's case (Jira `PROJ-123`), so the platform can link the branch.
The number comes from the ticket's title. A title without one (older tickets): leave it out of
the name and say so.
Reading a branch: the ID is the part after `TICKET<NNN>-` (or the first part, for old branches).

## Commit body
`Ticket: TICKET<NNN> (<id>)`. Older commits say `Ticket: <id>`; readers accept both.
