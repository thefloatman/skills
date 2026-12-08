# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A Claude Code plugin named `floatman` (`.claude-plugin/plugin.json`, listed by
`.claude-plugin/marketplace.json`). Each folder under `skills/` is one skill: a `SKILL.md`, plus
optional `reference/`, `templates/` and `scripts/`. Skills are invoked as `floatman:<name>`. There is
no build step: the Markdown is the product.

## Checks

The only code is four Python scripts, and each one carries its own asserts:

```bash
python3 skills/commit/scripts/trailers.py --self-test   # prints "self-test ok"; warning: lines are expected
python3 skills/commit/scripts/ai_log_note.py --self-test # prints "self-test ok"
python3 skills/design-review/scripts/frames.py          # pass = usage line (exit 1); fail = AssertionError
python3 hooks/terminal_notice.py --self-test            # prints "self-test ok"
```

Run them after you change a script. After you change skills, use `grep` to check that each relative
link (`../ticket-pick/reference/tickets.md` and similar) still points to a file that exists.

## How the skills fit together

- **Ticket workflow:** `flow` routes a request to `ticket-creation`, `ticket-recommend` or a ticket
  ID, then follows `ticket-loop`. The loop runs these steps in order: `ticket-pick`,
  `ticket-research`, `ticket-plan`, `ticket-implement`, `ticket-review`, `ticket-ship`. Every step
  states its **Input** and **Leaves** contract, and the next step relies on it. When you change one
  step's output, check the steps that consume it.
- **Users invoke four skills directly:** `flow`, `ticket-loop`, `init-project` and
  `refresh-project` have
  `disable-model-invocation: true`. Claude cannot invoke them, so `flow` reads
  `ticket-loop/SKILL.md` and follows it instead of calling it.
- **Shared references** that many skills link to:
  - `ticket-pick/reference/tickets.md` defines the ticket operations, written in **bold** in the
    skills (**show**, **list-open**, **comment**). It also defines the platform adapters
    `markdown.md`, `git-bug.md`, `jira.md` and `trello.md`, and the menu init-project asks with,
    sorted by token cost. Skills stay platform-neutral.
  - `commit/reference/ask.md` sets how every skill asks the user (yes or no, a pick, an open
    answer) and reports a stop. Both go to the Plannotator Inbox when it is available, otherwise to
    AskUserQuestion and the chat. It also says what to tell the user on No, and how terminal-only
    steps (`/clear`, permission prompts) are announced as Inbox action items.
  - `commit/reference/harness.md` names the capabilities skills use in **bold** (**delegate-read**,
    **run-long**, **open-browser**, **load-mcp**), `<scratchpad>` and other terms, each with a
    fallback for harnesses without that tool. Keep Claude Code tool names out of skills: put them
    there. `commit/scripts/trailers.py` has one session reader per harness (`READERS`).
  - `ticket-review/reference/criteria.md` lists the reviewer criteria, which of the two reviewers covers each, its model and the
    JSON output format.
- **Design skills:** `design-init/reference/design-tools.md` defines the design operations
  (**ready**, **setup**, **design**, **export**, **link**), the menu sorted by token cost, and one
  driver per tool in `reference/tools/` (code, markdown, html, openpencil, mcp). `design-init`
  creates `design/` and sets up the tool the user picks. `design-ticket` designs a ticket's screens.
  `design-review` exports them and sends them to
  `doc-review`.
- **Plugin hook:** `hooks/hooks.json` runs `hooks/terminal_notice.py` on permission prompts. It
  posts an Inbox action item only while flow or ticket-loop has written its thread name to
  `<git-dir>/floatman-inbox-thread`.
- **`init-project`** prepares a *target* repo from `templates/`: `AGENTS.md`, `docs/`, `design/`,
  `.logs/` and the ticket platform. It never moves code. The user picks the floatman folder (repo
  root, `floatman/` or `.floatman/`); `AGENTS.md` records it as `Floatman folder:`, and skills
  resolve `docs/`, `design/` and `.logs/` under it (`ticket-pick/reference/tickets.md`, Floatman
  folder). The other skills read those rules from the target repo's `AGENTS.md`.
  `refresh-project` checks that setup against init-project's steps and templates, asks the user to
  confirm it and applies only the fixes they pick. When you change init-project, update its checks.

## Rules the skills follow (keep them when editing)

- Every commit goes through `floatman:commit`. Its `trailers.py` reads the audit trailers from the
  live session; never type trailer values by hand. Ticket work commits on the ticket branch, and
  `ticket-ship` squashes the branch and fast-forwards `main`.
- Commit, push, ship and similar actions need the user's explicit yes, asked per `ask.md`.
- Intermediate files (research, diffs, review pages) go in the scratchpad and are never committed.
- Model choice: read-only subagents name a model on each spawn (Agent tool `model`). Research
  subagents use sonnet or haiku. Reviewers: correctness+security on sonnet, scope+tests on haiku. The main model plans, writes all code,
  filters findings and talks to the user. `ticket-implement` is single-writer: it never delegates
  edits.
- Write skill text the way the existing skills read: short imperative steps, one rule per line,
  each step ending with what it returns.

## Repo conventions

- Commit titles: `<skill or area>: <what changed>`, at most 50 characters, e.g.
  `design-review: export frames with plain commands`.
- Plugin version is `version` in `.claude-plugin/plugin.json`. Bump it in its own commit, e.g.
  `Bump plugin version to 0.6.1`.
