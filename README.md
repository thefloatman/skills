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

| Agent | Run `pm-init-project` |
|---|---|
| Claude Code (plugin) | `/floatman:pm-init-project` |
| OpenCode | `@pm-init-project`, or ask "run pm-init-project" |
| Any other agent | Its skill command, or ask "run the floatman pm-init-project skill" |

`flow`, `setup-floatman-skills`, `upgrade-floatman-skills`, `loop-engineering`, `pm-init-project`, `pm-upgrade-project` and
`loop-qa` start only when you ask for them; the agent runs the other skills on its own when the workflow
reaches them.

### 2. Run floatman `setup-floatman-skills`

Once per machine. It checks the tools the skills use (git, python3, Plannotator, npx, and git-bug or
OpenPencil if you plan to use them), tells you what falls back to the chat, and installs only what
you say yes to.

### 3. Run floatman `pm-init-project`

Once per repo. It asks where floatman keeps its docs, your components and stories, where tickets
live (Markdown, git-bug, Jira, Trello) and, for a UI, how screens are designed (code, Markdown,
HTML, or a design tool through MCP). Change any of it later with floatman `pm-upgrade-project`.

### 4. Run floatman `flow`

Give it an idea, a ticket ID or doc files. It sorts the request into engineering, design, docs or
QA, and runs that subset: engineering takes the work from ticket to shipped commit. Every ticket
carries one `subset:` label (`engineering`, `design`, `docs`, `qa`, `other`), set when it is created,
so a ticket ID goes straight to the right subset.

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
still run in parallel there; the `eng-reviewer` agent definition is Claude Code only, and other
agents use a general subagent told to stay read-only. Commit trailers read Claude Code sessions only so far; adding a
reader for another harness is one function in
[trailers.py](skills/commit/scripts/trailers.py).

### You pick: tickets and design

`pm-init-project` asks where tickets live and how screens are designed. Each menu is sorted by token
cost, cheapest first; change your pick later with `pm-upgrade-project`.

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
  flow["flow"] --> pm
  flow --> docs
  flow --> qa
  subgraph pm[project management]
    create[pm-ticket-creation]
    rec[pm-ticket-recommend]
  end
  pm --> loop
  pm --> design
  subgraph loop[loop-engineering]
    pick[pm-ticket-pick] --> research[pm-ticket-research] --> plan[pm-ticket-plan] --> impl[eng-implement] --> review[eng-review] --> ship[eng-ship]
    review -- changes requested --> plan
  end
  subgraph design[design]
    dt[design-ticket] --> dr[design-review]
  end
  subgraph docs[docs]
    drv[docs-review]
    dv[docs-visuals]
  end
  subgraph qa[loop-qa]
    tc[qa-test-cases] --> tb[qa-test-build]
  end
  repo[("docs/qa/<br/>test repository")]
  tc --> repo
  plan -. runs .-> tc
  repo --> impl
```

_`flow` picks a subset. Engineering and design get their ticket from project management (create
or recommend); engineering then runs the loop, where review sends work back to planning. The test
repository (`docs/qa/`, cases per feature and user flow) is the source of truth for manual testing
and automation: planning updates its cases, implement and qa-test-build automate them._

- Each ticket gets its own branch. Every round is committed there, and `eng-ship` squashes the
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
  rCode(["pm-ticket-research: Code<br/><i>Sonnet subagent</i>"]) --> plan
  rCtx(["pm-ticket-research: Context, External<br/><i>Haiku subagents</i>"]) --> plan
  plan["pm-ticket-plan<br/><b>main model</b>"] --> impl["eng-implement<br/><b>main model</b>, only writer"]
  impl --> checks{{"format, lint, tests<br/><i>repo scripts</i>"}}
  checks --> rev(["eng-review: 2 reviewers<br/>correctness+security (Sonnet), scope+tests (Haiku)<br/><i>subagents</i>"])
  rev --> fix["filter + fix findings<br/><b>main model</b>"]
  fix -. "until clean, max 3 rounds" .-> checks
  fix --> human{{"you, in Plannotator"}}
  human -- approved --> ship["eng-ship<br/><b>main model</b>"]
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

| Subset | Skill | Use |
|---|---|---|
| Start | `setup-floatman-skills` | Check and install the tools the skills use, once per machine |
| Start | `upgrade-floatman-skills` | Update the skills to the latest version, then recheck the tools |
| Start | `flow [idea \| ticket-id \| filter \| files]` | One entry point: picks the subset and runs it |
| Project management | `pm-init-project [components]` | Set up a repo for the workflow: `AGENTS.md`, `docs/`, `design/`, `.logs/` (at the root, in `floatman/` or `.floatman/`), ticket platform |
| Project management | `pm-upgrade-project` | Bring a repo already using floatman up to the latest flow: check its setup, confirm it with you, fix what you pick |
| Project management | `pm-grill [idea \| file]` | Grill you in rounds until every decision is settled; record terms in the glossary and DRs worth writing |
| Project management | `pm-ticket-creation [feature or problem]` | Interview in rounds, then file a developer-ready ticket |
| Project management | `pm-ticket-recommend [filter]` | Rank open tickets and let you choose one |
| Project management | `pm-ticket-pick [ticket-id]` | Mark a ticket in-progress and create its branch |
| Project management | `pm-ticket-research` | Research the ticket with read-only subagents |
| Project management | `pm-ticket-plan` | Write the plan and get it approved |
| Engineering | `loop-engineering [ticket-id \| filter]` | Run pick through ship for one ticket |
| Engineering | `eng-implement` | Implement the approved plan test first, run the checks, commit |
| Engineering | `eng-review` | Reviewer subagents, fixes, then your verdict |
| Engineering | `eng-ship` | Squash, fast-forward `main`, close the ticket, push |
| Design | `design-init` | Create `design/`: brand guide, tokens, and the design tool you pick |
| Design | `design-ticket [ticket-id]` | Design a ticket's screens with the repo's design tool |
| Design | `design-review [ticket-id \| page name]` | Review a ticket's design |
| Docs | `docs-review [files...]` | Review docs in Plannotator |
| Docs | `docs-visuals [files or folders...]` | Add Mermaid diagrams to docs and check they render |
| QA | `loop-qa [ticket-id \| feature]` | Write the test cases, have them approved, automate the levels you pick |
| QA | `qa-test-cases [ticket-id \| feature]` | Add, change or deprecate cases in the test repository (`docs/qa/`) |
| QA | `qa-test-build [unit \| integration \| e2e] [case IDs \| feature]` | Automate approved cases in the repo's test framework |
| Shared | `commit` | Commit staged changes with AI audit trailers |

## Credits

Some floatman ideas come from [Matt Pocock's skills](https://github.com/mattpocock/skills) (MIT),
rewritten for the floatman flow:

| His skill | In floatman |
|---|---|
| [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) (behind `grill-me`) | Interview rounds in [grilling.md](skills/commit/reference/grilling.md), used by `pm-grill`, `pm-ticket-creation` and `pm-ticket-plan` |
| [`domain-modeling`](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) (behind `grill-with-docs`) | The glossary (`docs/GLOSSARY.md`) and when a decision record is worth writing |
| [`tdd`](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | The red-green-refactor loop in `eng-implement` |

## License

[MIT](LICENSE)
