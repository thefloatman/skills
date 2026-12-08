# floatman

Claude Code skills for taking a ticket from idea to shipped commit: research, plan, implement,
review and ship, with the user approving each step. It ships as a Claude Code plugin.

## Installation (30-second setup)

Pick one install method per agent. Installing both gives you every skill twice.

### 1. Get the skills

**Claude Code** (plugin; update it from the `/plugin` menu):

```
claude plugin marketplace add thefloatman/floatman-skills
claude plugin install floatman@floatman
```

Or inside a session: `/plugin marketplace add thefloatman/floatman-skills`, then
`/plugin install floatman@floatman`. Skills are invoked as `/floatman:<name>`.

**Any other agent** (Codex, OpenCode, Cursor, ...; copies editable files, updated by hand):

```
npx skills@latest add thefloatman/floatman-skills -a <agent>   # omit -a to choose
```

Update with `npx skills@latest update`. The skills are written for Claude Code first: in other
agents, plan approval, subagents and commit trailers may not work yet.

### 2. Run `/floatman:init-project`

Once per repo. It asks where floatman keeps its docs, your components and stories, where tickets
live (Markdown, git-bug, Jira, Trello) and, for a UI, how screens are designed (code, Markdown,
HTML, or a design tool through MCP). Change any of it later with `/floatman:refresh-project`.

### 3. Run `/floatman:flow`

Give it an idea or a ticket ID, and it takes the work from ticket to shipped commit.

## Requirements

| Needed for | Tool |
|---|---|
| Everything | Claude Code and git |
| Reviews and approvals | [Plannotator](https://github.com/backnotprop/plannotator) |
| Commit trailers, AI session log notes, design export | `python3` |
| Diagram render check | `npx` (runs `@mermaid-js/mermaid-cli`) and Chrome |

### You pick: tickets and design

`init-project` asks where tickets live and how screens are designed. Each menu is sorted by token
cost, cheapest first; change your pick later with `refresh-project`.

| Tickets (`Ticket platform:`) | Tokens | Needs |
|---|---|---|
| Markdown files in the repo | Lowest | Nothing |
| git-bug | Low | [git-bug](https://github.com/git-bug/git-bug) |
| Jira | High | The claude.ai Atlassian connector |
| Trello | High | A Trello MCP server |

| Design (`Design tool:`) | Extra tokens per UI ticket | Needs |
|---|---|---|
| Build in code | About none | Nothing |
| Markdown wireframes | Low | Nothing |
| HTML mockups | Medium | Nothing |
| Design tool through MCP: OpenPencil, Figma, Penpot | High | The tool and its MCP server or CLI |

External trackers and design tools may not be 100% compatible with the floatman flow, especially
with custom workflows or other MCP servers. If something does not fit, open an
[issue](https://github.com/thefloatman/floatman-skills/issues), or write your own adapter and point
`AGENTS.md` at it (`Ticket adapter: <path>`, `Design driver: <path>`).

## Workflow

```mermaid
flowchart LR
  flow["/floatman:flow"] --> create[ticket-creation]
  flow --> rec[ticket-recommend]
  create --> loop
  rec --> loop
  subgraph loop[ticket-loop]
    pick[ticket-pick] --> research[ticket-research] --> plan[ticket-plan] --> impl[ticket-implement] --> review[ticket-review] --> ship[ticket-ship]
    review -- changes requested --> plan
  end
```

_`flow` turns an idea into a ticket, or recommends one, then runs the loop. Review sends work back to planning._

- Each ticket gets its own branch. Every round is committed there, and `ticket-ship` squashes the
  branch and fast-forwards `main`.
- Commit, push, close and ship each wait for your explicit yes, asked in the Plannotator Inbox
  when it is running.
- Opt-in (`## AI Session Logs` in the repo's `AGENTS.md`): each commit's session transcript is
  stored, trimmed and scrubbed of PII, as a git note on `refs/notes/ai-logs`.
- Research and review run in read-only subagents on cheaper models (Sonnet, Haiku). The main
  model plans, writes all code and decides which review findings are real.

## Who does what

Subagents read and review; one agent writes.

```mermaid
flowchart LR
  rCode(["ticket-research: Code<br/><i>Sonnet subagent</i>"]) --> plan
  rCtx(["ticket-research: Context, External<br/><i>Haiku subagents</i>"]) --> plan
  plan["ticket-plan<br/><b>main model</b>"] --> impl["ticket-implement<br/><b>main model</b>, only writer"]
  impl --> checks{{"format, lint, tests<br/><i>repo scripts</i>"}}
  checks --> rev(["ticket-review: 2 reviewers<br/>correctness+security (Sonnet), scope+tests (Haiku)<br/><i>subagents</i>"])
  rev --> fix["filter + fix findings<br/><b>main model</b>"]
  fix -. "until clean, max 3 rounds" .-> checks
  fix --> human{{"you, in Plannotator"}}
  human -- approved --> ship["ticket-ship<br/><b>main model</b>"]
  human -- "changes requested" --> plan
```

_Rounded: read-only subagents on cheaper models. Square: the main model, the only one that writes. Hexagon: gates with no model. Subagents return summaries or JSON findings, never edits._

### Which model where

| Model | Used for | Why it is safe |
|---|---|---|
| Haiku | Research lookups: specs, DRs, related tickets, `git log`, library docs. Ticket ranking when 10+ are open | Returns facts with `file:line` or URLs; the main model merges and marks unchecked claims |
| Sonnet | Code research; all four review criteria | The main model rereads every finding and dismisses the ones that are not real |
| Main model | Plan, implement, fix, talk to you, commit, ship | Holds the full context; the only writer to the code |
| Scripts | Format, lint, tests, commit trailers, frame export | No model: objective and cheap |

### Spawn a subagent, or keep it in the main agent?

| Spawn a subagent when | Keep it in the main agent when |
|---|---|
| Reading many files or tickets and only the conclusion matters | Each step depends on the one before |
| Independent checks can run in parallel (one reviewer per criterion) | The work edits code: one writer, no parallel edits |
| A review should be free of the author's reasoning | The task is small: a subagent's startup costs more than it saves |

## Skills

| Skill | Use |
|---|---|
| `init-project [components]` | Set up a repo for the workflow: `AGENTS.md`, `docs/`, `design/`, `.logs/` (at the root, in `floatman/` or `.floatman/`), ticket platform |
| `refresh-project` | Check the init-project setup, confirm it with you, fix what you pick |
| `flow [idea \| ticket-id \| filter]` | One entry point from idea to shipped ticket |
| `ticket-loop [ticket-id \| filter]` | Run pick through ship for one ticket |
| `ticket-creation [feature or problem]` | Interview, then file a developer-ready ticket |
| `ticket-recommend [filter]` | Rank open tickets and let you choose one |
| `ticket-pick [ticket-id]` | Mark a ticket in-progress and create its branch |
| `ticket-research` | Research the ticket with read-only subagents |
| `ticket-plan` | Write the plan and get it approved |
| `ticket-implement` | Implement the approved plan, run the checks, commit |
| `ticket-review` | Reviewer subagents, fixes, then your verdict |
| `ticket-ship` | Squash, fast-forward `main`, close the ticket, push |
| `commit` | Commit staged changes with AI audit trailers |
| `doc-review [files...]` | Review docs in Plannotator |
| `doc-visuals [files or folders...]` | Add Mermaid diagrams to docs and check they render |
| `design-init` | Create `design/`: brand guide, tokens, and the design tool you pick |
| `design-ticket [ticket-id]` | Design a ticket's screens with the repo's design tool |
| `design-review [ticket-id \| page name]` | Review a ticket's design |

## License

[MIT](LICENSE)
