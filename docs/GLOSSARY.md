# Glossary

<!-- Format adapted from Matt Pocock's domain-modeling skill (https://github.com/mattpocock/skills, MIT). -->

The words this project uses for its own concepts. Code, specs, tickets and test cases use these
terms; the names under _Avoid_ are not used.

Rules: one or two sentences per term, saying what it is, not how it is built. Bold another term
when a definition uses it. Only terms of this project, no general programming words. Group terms
under `###` headings when clusters form.

## Terms

**Build rule**:
The domain-specific way a **Domain implement skill** tells `implement` to build, e.g.
red-green-refactor for code. Without one, `implement` checks each acceptance criterion by hand.
_Avoid_: strategy, mode

**Crucial flow**:
A user flow in `docs/qa/` whose main-path case is P1, such as sign up or checkout. Only a crucial
flow gets an e2e test, at most one, on its main path.
_Avoid_: critical path, happy flow

**Domain implement skill**:
`eng-implement`, `design-implement`, `qa-implement`, `docs-implement` or `pm-implement`: a skill that
runs `implement` with its **Build rule**. Loops call these, never `implement` directly.
_Avoid_: implement variant

**Eval runner**:
`evals/run.py`: runs each behaviour case with a real agent (Claude Code or opencode) in a Docker
container, then grades it with the case's `check.py`. Run on demand, never in pre-commit.
_Avoid_: harness, eval framework

**Fake agent**:
A scripted stand-in for an agent that acts out a good or a bad run (asks and stops, commits without
asking, commits twice), used on every commit to prove each `check.py` catches the bad runs.
_Avoid_: mock agent, stub

**Hook adapter**:
The small per-agent piece (a hooks file entry or plugin code) that turns one agent's "waiting for
you" event into a call to the **Hook core**. A new agent needs only a new adapter (ADR003).
_Avoid_: hook wrapper, platform hook

**Hook core**:
`hooks/terminal_notice.py`: given a folder and a message, it finds the flow's Inbox thread from the
marker file and posts the **Terminal notice**. It knows no agent.
_Avoid_: notice script, hook runner

**Lite**:
The project setting (`Flow: lite` in `AGENTS.md`) that makes `/flow` take a short path: a short plan,
the build and a diff review. Without it a project runs the full flow.
_Avoid_: lite mode, simple flow

**Native install**:
The install command a coding agent offers for itself: the Claude Code plugin, the Codex plugin, the
OpenCode plugin. It installs and updates floatman as one unit.
_Avoid_: plugin install, marketplace install

**Needs**:
The line on a test case naming what its automated test needs to run: `none`, `postgres container`,
`full stack + browser`. It shows the test's cost when the case is approved.
_Avoid_: dependencies field, cost

**Quick flow**:
The `/floatman:quick-flow` route: one small request, a plan gate and a diff gate, then a commit on
`main`. No ticket, no subagents.
_Avoid_: lite flow, demo flow

**Terminal notice**:
The Inbox message saying the agent waits in the terminal for something the Inbox cannot answer,
such as a permission prompt. Posted only while flow or a loop runs.
_Avoid_: permission notification, terminal alert
