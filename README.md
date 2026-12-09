# Floatman Skills

Agent skills for taking a ticket from idea to shipped commit: research, plan, implement, review
and ship, with you approving each step. They are plain `SKILL.md` files, so they run in any coding
agent that reads skills: Claude Code, OpenCode, Codex, Pi, Cursor and others. Claude Code also gets
them as a plugin.

## Installation (30-second setup)

Pick one install method per agent. Installing twice gives you every skill twice.

### 1. Get the skills

**Claude Code** (plugin; update it from the `/plugin` menu):

```
claude plugin marketplace add thefloatman/floatman-skills
claude plugin install floatman@floatman
```

Or inside a session: `/plugin marketplace add thefloatman/floatman-skills`, then
`/plugin install floatman@floatman`. Skills are invoked as `/floatman:<name>`.

**OpenCode** (point it at a clone; update with `git pull`). Clone the repo, then add its `skills/`
folder to `~/.config/opencode/opencode.json`:

```
git clone https://github.com/thefloatman/floatman-skills ~/floatman-skills
```

```jsonc
{ "skills": ["~/floatman-skills/skills"] }
```

**Any agent** (OpenCode, Codex, Pi, Cursor, ...; copies editable files, updated by hand):

```
npx skills@latest add thefloatman/floatman-skills -a <agent>   # omit -a to choose
```

Update with `npx skills@latest update`. Every skill runs there too, with chat fallbacks where the
agent lacks a tool: see [Best setup vs minimal setup](#best-setup-vs-minimal-setup).

### Running a skill

This README writes skills as `floatman <name>`. How you start one depends on the agent:

| Agent | Run `init-project` |
|---|---|
| Claude Code (plugin) | `/floatman:init-project` |
| OpenCode | `@init-project`, or ask "run init-project" |
| Any other agent | Its skill command, or ask "run the floatman init-project skill" |

`flow`, `ticket-loop`, `init-project` and `refresh-project` start only when you ask for them; the
agent runs the other skills on its own when the workflow reaches them.

### 2. Run floatman `init-project`

Once per repo. It asks where floatman keeps its docs, your components and stories, where tickets
live (Markdown, git-bug, Jira, Trello) and, for a UI, how screens are designed (code, Markdown,
HTML, or a design tool through MCP). Change any of it later with floatman `refresh-project`.

### 3. Run floatman `flow`

Give it an idea or a ticket ID, and it takes the work from ticket to shipped commit.

## Requirements

floatman works with just an agent and git. Each extra tool makes a step nicer or cheaper; without
it, the skill falls back to the chat. Where the fallbacks are defined:
[harness.md](skills/commit/reference/harness.md) and [ask.md](skills/commit/reference/ask.md).

### Best setup vs minimal setup

| Step | Best: Claude Code + extras | Minimal: any agent, nothing else |
|---|---|---|
| Questions and approvals | Plannotator Inbox: answer later, nothing blocks | Asked in the chat; the agent waits for you |
| Plan, spec and design review | Plannotator: annotate lines in the browser, one gate | Files listed in the chat, you reply "approved" or what to change |
| Code review verdict | Plannotator diff review with the AI findings pre-annotated | `git diff --stat` and findings in the chat, you approve or request changes |
| Research and AI review | Parallel read-only subagents on cheaper models (Sonnet, Haiku, or your agent's matching tiers) | The main agent reads one focus after another: slower, more tokens on the main model |
| Commit trailers | Model, session, effort, tools used, transcript name | `AI-Harness: unknown` only |
| AI session log notes (opt-in) | Scrubbed transcript as a git note | Skipped, with a warning |
| Diagram render check | `npx` + mermaid-cli + Chrome | Skipped; diagrams kept simple |
| Tickets and design | Any option below | Markdown tickets; build in code or Markdown wireframes |

The best setup needs:

| Tool | For |
|---|---|
| [Claude Code](https://claude.com/claude-code) | Plugin install, subagents with model choice, session data for commit trailers |
| [Plannotator](https://github.com/backnotprop/plannotator) | Reviews in the browser and the Inbox |
| `python3` | Commit trailers, session log notes, design frame export |
| `npx` and Chrome | Mermaid diagram render check |

Other agents (OpenCode, Codex, Pi, Cursor, ...) sit in between: they get every step, with the
fallback wherever they lack a tool. OpenCode, for example, has subagents, so research and review
still run in parallel there; the `ticket-reviewer` agent definition is Claude Code only, and other
agents use a general subagent told to stay read-only. Commit trailers read Claude Code sessions only so far; adding a
reader for another harness is one function in
[trailers.py](skills/commit/scripts/trailers.py).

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
  flow["flow"] --> create[ticket-creation]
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
- Research and review run in read-only subagents on cheaper models (Sonnet and Haiku in Claude
  Code; the matching tiers elsewhere). The main model plans, writes all code and decides which
  review findings are real.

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

Start each one the way your agent runs skills ([Running a skill](#running-a-skill)).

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
