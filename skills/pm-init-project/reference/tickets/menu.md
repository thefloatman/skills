# Ticket platform menu

Used by pm-init-project and pm-upgrade-project to set up a project's ticket platform.
Operations and concepts: [tickets.md](tickets.md).

## Which platform
- Repo `AGENTS.md`, section `## Task Tracking`, line `Ticket platform: <name>`.
- No such line: `git-bug` (repos set up before the line existed).
- Adapters: `markdown` -> [markdown.md](markdown.md), `git-bug` -> [git-bug.md](git-bug.md),
  `jira` -> [jira.md](jira.md), `trello` -> [trello.md](trello.md).
- A line `Ticket adapter: <path>` (a repo file) wins over the list: the repo's own adapter, for a
  platform floatman does not cover. It maps the same concepts and operations.
- Any other value with no `Ticket adapter:` line: say the platform is not supported yet and stop.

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
or write your own adapter (start from the plugin's `shared/tickets/jira.md`, keep it
in the repo and set `Ticket adapter: <path>` in `AGENTS.md`)."
