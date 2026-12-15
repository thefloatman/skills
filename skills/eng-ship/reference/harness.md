# Harness capabilities

floatman runs in any coding agent that reads skills: Claude Code, Codex, OpenCode and others. The
skills name a capability in **bold**; this file says how to do it with the tool you have, and what
to do without it. Check which tools you have; never guess which harness you are in.
Asking the user: [ask.md](ask.md). Reviews: `floatman:docs-review`.

## Capabilities

| Capability | You have the tool | Otherwise |
|---|---|---|
| **delegate-read** | A subagent tool: spawn one read-only subagent per focus, all in one turn so they run in parallel. Type: a read-only or explore type if listed, else a general one told never to edit, write, commit or run anything that changes state. Model: the one the skill names when the tool takes a model (below); else the default. | Do each focus yourself, one after another, read-only. Keep only the summary each focus would return. |
| **run-long** | Background commands: run it in the background with a long timeout (Claude Code: `run_in_background: true`, `timeout: 7200000`), go on, read its output when it ends. | Run it in the foreground with the longest timeout you have; tell the user it waits for them. |
| **open-browser** | A browser pane tool (Claude Code desktop: `preview_start`): open the URL there, beside the chat. | Give the URL in the chat. |
| **load-mcp** | Deferred MCP tools (Claude Code: ToolSearch `<server name>`): load them first. | They are listed already: use them. None listed: the server is not connected; say so. |

**Models.** Skills name Claude models by tier: `haiku` is the cheapest fast model, `sonnet` the
mid-tier one. Another harness: use its matching tier, or the default when it has no choice.

## Terms

- `<scratchpad>`: the scratch directory the harness gives this session. None:
  `<git-dir>/floatman/tmp/` (`git rev-parse --absolute-git-dir`), inside `.git` so never committed.
- `$ARGUMENTS` not filled in: it means the text the user gave with the request.
- `floatman:<name>` and `/floatman:<name>`: the floatman skill `<name>` (plain `<name>` where the
  harness has no plugin namespace). Run it the way the harness runs skills; it cannot: read that
  skill's `SKILL.md` and follow it. Not installed: [Missing skills](#missing-skills).
- `flow`, `idea`, `fix`, `quick-flow`, `setup-floatman-skills`, `upgrade-floatman-skills`, `loop-engineering`, `pm-init-project`, `pm-upgrade-project`, `loop-qa`, `loop-pm`, `loop-design`, `loop-docs`: run only
  when the user asks for them.
- "Claude", "as Claude": the agent running the skill, whatever its model.

## Scripts

`commit/scripts/trailers.py` reads the session through one reader per harness. Claude Code has a
reader; any other harness gets `AI-Harness: unknown` and no model, session or tool trailers (with
`warning:` lines). The transcript note (`ai_log_note.py`) needs a reader's transcript and skips
otherwise. A new harness: add a reader there, never type trailer values by hand.

## Version check

flow and loop-engineering run this first; it never blocks.

1. Plugin version: `version` in `.claude-plugin/plugin.json`, two folders up from the skill's
   folder (`<skill dir>/../../.claude-plugin/plugin.json`). No such file (a copied install): skip.
2. Repo version: the `Floatman version:` line in the root `AGENTS.md`. No `AGENTS.md`: skip.
3. Different or missing line: tell the user in one line, then go on: "floatman is <plugin version>,
   this repo was set up with <repo version or 'an older version'>: run
   `/floatman:pm-upgrade-project` (and `/floatman:upgrade-floatman-skills` if tools changed)."

## Floatman folder
- Repo `AGENTS.md`, section `## Repo Layout`, line `Floatman folder: <dir>`: `.` (repo root),
  `floatman` or `.floatman`. Set by pm-init-project.
- No such line: `.` (repos set up before the line existed).
- The skills write `docs/`, `design/` and `.logs/` short. Each one means `<dir>/docs/`,
  `<dir>/design/`, `<dir>/.logs/`. `AGENTS.md` and `scripts/gb` stay at the repo root.
- Code lives wherever the repo keeps it. No skill moves code.

## Project files

Ticket and design files live in the project, so every skill reads the same ones:

- `docs/floatman/tickets.md` names the ticket concepts and **operations**; the adapter named by
  `Ticket adapter:` in `AGENTS.md` says how to run them (pm-init-project writes
  `docs/floatman/ticket-adapter.md`; a repo may point at its own).
- `docs/floatman/design-tools.md` names the design **operations** and rules; the driver named by
  `Design driver:` runs them (design-init writes `docs/floatman/design-driver.md`).
  `Design tool: none`: the project has no UI; design skills say so and stop.
- Read them before the first ticket or design operation in a session; the adapter's setup steps
  come first.
- Missing (no `AGENTS.md`, or a project set up before these files): tell the user to run
  `/floatman:pm-upgrade-project` (or `/floatman:pm-init-project` for a new project) and stop.

## Missing skills

Each floatman skill installs on its own, so a skill a step names may be missing. Use its fallback
below and say in one line that you did; no fallback: tell the user to install it and stop at that
step. Install one: `npx skills add thefloatman/floatman-skills --skill <name>`; all of them:
`--skill '*'` (the Claude Code plugin always has all of them).

| Missing skill | Fallback |
|---|---|
| `commit` | After the user's yes per `ask.md`: `git commit -F <message file>`, no audit trailers. |
| `docs-review` | List the files in the chat; ask "approved" or what to change, per `ask.md`. |
| `docs-visuals` | Skip the diagrams; keep any Mermaid block simple. |
| `pm-ticket-research` | Read the code, docs and related tickets yourself; write the summary it would. |
| `qa-test-cases` | The plan's Tests section names one test per acceptance criterion instead of case IDs. |
| `design-ticket` | No design step: say the ticket's UI is built straight in code. |
| `implement` | Build the approved input with the caller's build rule, run the repo's checks, then stage only the round's files and run `floatman:commit` (it asks yes or no; or its fallback). |
| any other | None. |
