# floatman

Claude Code skills for taking a ticket from idea to shipped commit: research, plan, implement,
review and ship, with the user approving each step. It ships as a Claude Code plugin.

## Install

```
/plugin marketplace add thefloatman/floatman-skills
/plugin install floatman@floatman
```

Skills are invoked as `/floatman:<name>`.

## Requirements

| Needed for | Tool |
|---|---|
| Reviews and approvals | [Plannotator](https://github.com/backnotprop/plannotator) |
| Tickets | [git-bug](https://github.com/git-bug/git-bug), or Jira through the claude.ai Atlassian connector |
| Commit trailers, AI session log notes, design export | `python3` |
| Diagram render check | `npx` (runs `@mermaid-js/mermaid-cli`) and Chrome |
| Design skills (optional) | OpenPencil and its `op` CLI |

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
| `design-init` | Create `design/`: brand guide, tokens, OpenPencil file |
| `design-ticket [ticket-id]` | Design a ticket's screens in OpenPencil |
| `design-review [ticket-id \| page name]` | Review a ticket's design in Plannotator |

## License

[MIT](LICENSE)
