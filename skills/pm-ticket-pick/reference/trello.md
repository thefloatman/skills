# Trello adapter

Operations and concepts: [tickets.md](tickets.md). `Ticket platform: trello`.

Trello is reached only through a Trello MCP server the user adds; none ships with Claude Code.
Never use the Trello REST API, curl or a browser directly. Tool names differ per server: **load-mcp**
`trello` ([harness.md](../../commit/reference/harness.md)) and use the closest match for each
operation below.

## Setup (every session)
1. Load the Trello MCP tools. None: tell the user to add a Trello MCP server, and stop. Only
   `authenticate` listed: run it, give the user its link, wait until they sign in, load again.
   Failed to connect: tell the user and stop.
2. Read from `AGENTS.md` `## Task Tracking`: `Trello board` (ID or URL) and the list names for
   open, in progress and done.

## Concepts

| Concept | Trello |
|---|---|
| ID | The card's short link (8 characters in its URL, e.g. `aB3dE5fG`). Keep its case. |
| `type:`, `subset:`, `story:`, components, `blocked` | Board labels with those names. Missing on the board: create the label on first use. |
| `in-progress` | The card is in the `in progress` list. |
| Open / closed | In the `open` or `in progress` list / in the `done` list (or archived). |

## Operations

| Operation | How |
|---|---|
| **list-open** | Cards of the `open` and `in progress` lists: short link, name, labels, list, created (from the card ID or first action). Oldest first. |
| **list-closed** | Cards of the `done` list, newest first, at most 100. |
| **show** | The card: name, description, labels, list. |
| **comments** | The card's comment actions, oldest first. |
| **next-number** | All cards on the board, open and closed: max of `TICKET(\d+)` at the start of the name, plus 1. |
| **create** | A card in the `open` list: name (title), description (Markdown body), labels. |
| **edit** | The card's name and/or description. |
| **comment** | A comment on the card. |
| **label-add** / **label-rm** | Add or remove the board labels on the card. |
| **start** | Move the card to the `in progress` list. |
| **close** | **comment**, then move the card to the `done` list. |
| **sync** | Nothing: Trello writes are live. Push only git. |

Writes are live and visible to everyone on the board: the preview and yes the skills ask for come first.

## As Claude
The MCP server acts as the user's own Trello account; there is no identity switch.
Start every comment Claude writes with `[Claude] `, and say once per session that writes show under
the user's name.

## Setup (pm-init-project)
1. Run the session setup above.
2. List the user's boards; ask which one. Then ask which of its lists mean open, in progress and done.
3. Never create cards during setup.

## AGENTS.md block
pm-init-project writes this under `## Task Tracking`:

```markdown
Ticket platform: trello
Trello board: <board URL>
Trello lists: open = <list>, in progress = <list>, done = <list>

- Tickets are Trello cards, reached through a Trello MCP server. Claude's writes show under the
  user's account; Claude's comments start with `[Claude] `.
- `type:`, `subset:`, `story:` and component values are board labels.
- Branches and spec folders keep the card short link's case: `feature/TICKET007-aB3dE5fG-short-slug`.
```
