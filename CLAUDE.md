# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repo is

A Claude Code plugin named `floatman` (`.claude-plugin/plugin.json`, listed by
`.claude-plugin/marketplace.json`). Each folder under `skills/` is one skill: a `SKILL.md`, plus
optional `reference/`, `templates/` and `scripts/`. Skills are invoked as `floatman:<name>`. There is
no build step: the Markdown is the product.

## Checks

The only code is six Python scripts, and each one carries its own asserts:

```bash
python3 skills/commit/scripts/trailers.py --self-test   # prints "self-test ok"; warning: lines are expected
python3 skills/commit/scripts/ai_log_note.py --self-test # prints "self-test ok"
python3 skills/design-review/scripts/frames.py          # pass = usage line (exit 1); fail = AssertionError
python3 hooks/terminal_notice.py --self-test            # prints "self-test ok"
python3 scripts/sync_shared.py --self-test              # prints "self-test ok"
python3 scripts/check_skills.py --self-test             # prints "self-test ok"; the static IMP cases
```

Run them after you change a script. After you change skills, run `python3 scripts/sync_shared.py`
(pre-commit runs it with `--check`) and use `grep` to check that each relative link still points to
a file that exists.

The behaviour cases of `implement` (IMP-001, 002, 003, 006, 009, 010) and `qa-test-cases`
(QAS-004) run in the eval runner (QDR002): each case in `evals/` runs with a real agent in Docker
and is graded by its `check.py`.
Run it on demand after you change how a skill asks, branches or commits, never in pre-commit: each
case is a full agent session (about $0.30 on Claude). It needs Docker (`colima start`). Claude Code
needs `CLAUDE_CODE_OAUTH_TOKEN` (from `claude setup-token`) or `ANTHROPIC_API_KEY` in your
environment; opencode needs no login (its default model is free), and takes a provider key for
`--model`:

```bash
python3 evals/run.py                     # cases whose skills changed since main; all pass = exit 0
python3 evals/run.py --all --agent claude --model sonnet   # --model goes to every agent run
python3 evals/run.py --all --agent opencode   # free model, no Claude login needed
python3 evals/run.py --fake              # free, in pre-commit: fake agents vs each check.py
python3 evals/run.py --self-test         # free, in pre-commit
```

## Each skill installs alone

`npx skills add thefloatman/floatman-skills@<skill>` copies one skill folder, so a skill never links
into another skill's folder.

- **Behaviour files** live in `shared/` (`ask.md`, `harness.md`, `grilling.md`, `GLOSSARY.md`,
  `qa/`). A skill links its own copy (`reference/ask.md`); `scripts/sync_shared.py` makes the
  copies from the links. Edit `shared/`, never a copy.
- **Project files** live in the target repo: `pm-init-project` copies `shared/tickets/tickets.md`
  and the chosen adapter to `docs/floatman/`, `design-init` does the same for
  `shared/design/design-tools.md` and the driver. Other skills read them there
  (`harness.md`, Project files). Only `pm-init-project`, `pm-upgrade-project` and `design-init`
  carry every adapter, driver and menu.
- **Calls between skills** go by name (`floatman:commit`), never by a link into the other folder.
  A missing skill uses its fallback in `harness.md` (Missing skills). Only `flow` links into other
  skills (it needs all of them). `sync_shared.py --check` fails on any other cross-skill link.

## How the skills fit together

- **Subsets, shown by name prefix** (plugin skills must be flat folders): `setup-floatman-skills`,
  `upgrade-floatman-skills` and `flow` start everything; `idea` parks an idea as a spec and one
  ticket; `fix` makes a small fix with one review at the end. `flow` and `loop-engineering` run the
  version check in `harness.md`: `AGENTS.md` records `Floatman version:`, and a mismatch with
  `plugin.json` tells the user to upgrade. Each subset has a loop: `loop-pm` and `pm-*` (project management:
  grill, spec, tickets, init, upgrade, shared by the other subsets), `loop-engineering` and `eng-*`,
  `loop-design` and `design-*`, `loop-docs` and `docs-*`, `loop-qa` and `qa-*`. `commit` and
  `implement` are shared: each subset's skill (`eng-implement`, `design-implement`,
  `docs-implement`, `qa-implement`, `pm-implement`) runs `implement` with its build rule (ADR002). New skills take their subset's prefix.
- **Ticket workflow:** `flow` picks the subset, routes a request to `pm-ticket-creation`,
  `pm-ticket-recommend` or a ticket ID, then follows `loop-engineering` (or runs `design-ticket`,
  the docs skills, or follows `loop-qa`). `Flow: lite` in the target repo's `AGENTS.md` sends it down
  `flow/reference/lite.md` instead (only `flow` acts on that line; none means
  `full`; `pm-init-project` writes it, `pm-upgrade-project` switches it). The loop runs these steps
  in order: `pm-ticket-pick`,
  `pm-ticket-research`, `pm-ticket-plan`, `eng-implement`, `eng-review`, `eng-ship`. Every step
  states its **Input** and **Leaves** contract, and the next step relies on it. When you change one
  step's output, check the steps that consume it.
- **Users invoke thirteen skills directly:** `flow`, `idea`, `fix`, `quick-flow`,
  `setup-floatman-skills`, `upgrade-floatman-skills`, `pm-init-project`, `pm-upgrade-project` and
  the five `loop-*` skills have `disable-model-invocation: true`. Claude cannot invoke them, so `flow` reads a loop's
  `SKILL.md` and follows it instead of calling it. The design, docs and QA loops ship their ticket
  with `eng-ship`, their own review standing in for `eng-review`.
- **Test repository:** `shared/qa/` (copied to `pm-init-project/templates/docs/qa/`) defines it in the target repo:
  `docs/qa/<feature>/<flow>.md`, stable case IDs `<KEY>-<NNN>`, `Automated:` pointing at the test.
  `qa-test-cases` writes cases (also from `pm-ticket-plan`), `qa-test-build` and `eng-implement`
  automate them with the level guides in `qa-test-build/reference/`, `eng-review` reviewer B checks
  the link and the test cost, `pm-upgrade-project` checks the index.
- **Shared references** that many skills link to:
  - `shared/tickets/tickets.md` defines the ticket operations, written in **bold** in the
    skills (**show**, **list-open**, **comment**). The platform adapters are `markdown.md`,
    `git-bug.md`, `jira.md` and `trello.md` next to it, and `menu.md` is the menu pm-init-project
    asks with, sorted by token cost. Skills stay platform-neutral.
  - `shared/ask.md` sets how every skill asks the user (yes or no, a pick, an open
    answer) and reports a stop. Both go to the Plannotator Inbox when it is available, otherwise to
    AskUserQuestion and the chat. It also says what to tell the user on No, and how terminal-only
    steps (`/clear`, permission prompts) are announced as Inbox action items.
  - `shared/grilling.md` sets interviews in rounds (pm-grill, pm-ticket-creation,
    pm-ticket-plan), the glossary rules (`docs/GLOSSARY.md`) and when a DR is worth writing.
    Ideas adapted from other people's skills keep a one-line credit in the file and a row in the
    README's Credits.
  - `shared/harness.md` names the capabilities skills use in **bold** (**delegate-read**,
    **run-long**, **open-browser**, **load-mcp**), `<scratchpad>` and other terms, each with a
    fallback for harnesses without that tool. Keep Claude Code tool names out of skills: put them
    there. `commit/scripts/trailers.py` has one session reader per harness (`READERS`).
  - `eng-review/reference/criteria.md` lists the reviewer criteria, which of the two reviewers covers each, its model and the
    JSON output format.
- **Design skills:** `shared/design/design-tools.md` defines the design operations
  (**ready**, **setup**, **design**, **export**, **link**); `menu.md` is the menu sorted by token
  cost, with one driver per tool next to it (code, markdown, html, openpencil, mcp). `design-init`
  creates `design/` and sets up the tool the user picks. `design-ticket` designs a ticket's screens.
  `design-review` exports them and sends them to
  `docs-review`.
- **Plugin hooks (ADR003):** `hooks/terminal_notice.py` is the hook core; each agent has a hook
  adapter: `hooks/hooks.json` (Claude Code, `Notification`), `hooks/codex-hooks.json` (Codex,
  `PermissionRequest`, named in `.codex-plugin/plugin.json`) and `opencode.ts` (`permission.asked`).
  It posts an Inbox action item only while flow or a loop has written its thread name to
  `<git-dir>/floatman-inbox-thread`. A new agent: one new adapter, no skill change.
- **`pm-init-project`** prepares a *target* repo from `templates/`: `AGENTS.md`, `docs/`, `design/`,
  `.logs/` and the ticket platform. It never moves code. The user picks the floatman folder (repo
  root, `floatman/` or `.floatman/`); `AGENTS.md` records it as `Floatman folder:`, and skills
  resolve `docs/`, `design/` and `.logs/` under it (`shared/harness.md`, Floatman
  folder). The other skills read those rules from the target repo's `AGENTS.md`.
  `pm-upgrade-project` checks that setup against pm-init-project's steps and templates, asks the user to
  confirm it and applies only the fixes they pick. When you change pm-init-project, update its checks.

## Rules the skills follow (keep them when editing)

- Every commit goes through `floatman:commit`. Its `trailers.py` reads the audit trailers from the
  live session; never type trailer values by hand. Ticket work commits on the ticket branch, and
  `eng-ship` squashes the branch and fast-forwards `main`.
- Commit, push, ship and similar actions need the user's explicit yes, asked per `ask.md`.
- Intermediate files (research, diffs, review pages) go in the scratchpad and are never committed.
- Model choice: read-only subagents name a model on each spawn (Agent tool `model`). Research
  subagents use sonnet or haiku. Reviewers: correctness+security on sonnet, scope+tests on haiku. The main model plans, writes all code,
  filters findings and talks to the user. `implement` is single-writer: it never delegates
  edits.
- Write skill text the way the existing skills read: short imperative steps, one rule per line,
  each step ending with what it returns.

## Repo conventions

- Commit titles: `<skill or area>: <what changed>`, at most 50 characters, e.g.
  `design-review: export frames with plain commands`.
- Plugin version is `version` in `.claude-plugin/plugin.json`, repeated in
  `.codex-plugin/plugin.json` and `package.json` (`check_skills.py` INS-003 fails when they differ).
  Bump all three in its own commit, e.g. `Bump plugin version to 0.6.1`.
