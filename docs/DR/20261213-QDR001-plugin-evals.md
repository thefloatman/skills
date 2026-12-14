# QDR001: Run behaviour cases as plugin evals

**Status:** Superseded by QDR002
**Date:** December 13, 2026
**Authors:** thefloatman, Claude
**Impacted Domain / Area:** skills, tests
**Related:** TICKET003, TICKET002, ADR002, `docs/qa/implement/build-a-plan.md`

---

## Context

The static IMP cases run as asserts in `scripts/check_skills.py` (TICKET002). The behaviour cases
(does a skill ask before it edits, branch, commit once) need an agent to run the skills, so they
stayed `manual`. Claude Code 2.1.269+ ships `claude plugin eval`: each case runs the plugin in a
fresh headless session and grades the transcript and files.

```mermaid
flowchart LR
  skills[skill Markdown] --> static[check_skills.py: static IMP cases]
  skills -. no harness .-> manual[behaviour IMP cases: manual]
```
*Today the behaviour cases are only checked by a person running the skills.*

Facts that shape the cases (checked in TICKET003):

- One prompt per run; nobody answers back. AskUserQuestion is not offered, so a skill asks in the
  chat (ask.md) and the run ends.
- No git-state grader. Branches and commits are graded from the Bash calls in the trace
  (`tool_used`, `tool_order`), file contents with `regex`, the rest with an `llm` judge.
- Fixture repos need a `scaffold_script`, which runs only with `--scaffold`; Bash, Edit and Write
  need `--allow-tools`. Bash runs in an OS sandbox that blocks Xcode's `git` and shims.

## Options

### Option A: Stop at the question only
- Pros: one case per behaviour; nothing given up front.
- Cons: never checks what happens after yes (branch, one commit).

### Option B: Two cases per question
One case stops at the question (asked, nothing changed); one gives the yes up front through
`append_system_prompt` and grades the branch and commits.
- Pros: covers both halves; a skill that commits without asking fails the stop case.
- Cons: more cases, more cost per run.

### Option C: Replay a recorded transcript (`history_file`) and send "Yes"
- Pros: the real question and answer in one case.
- Cons: transcripts break whenever a skill's wording changes.

## Outcome

Option B, chosen by the user. Six cases in `evals/`, one per case ID, with shared fixtures in
`evals/_fixture/`. `runs: 1` and `--ablation none` keep a full run near $2. Graders check outcomes
(commits, files, the question) rather than which tool loaded a skill, since an agent may follow a
skill by reading its `SKILL.md`.

```mermaid
flowchart LR
  scaffold[_fixture: repo, ticket, plan] --> run[headless run: prompt + skill]
  run --> stop[stop cases: IMP-003, IMP-010]
  run --> yes[yes cases: IMP-001, 002, 006, 009]
  stop & yes --> graders[tool_used, tool_order, regex, llm]
```
*Each case builds its fixture, runs one prompt, and is graded on its Expected lines.*

## Consequences

- The e2e level is `claude plugin eval`, run on demand, never in pre-commit (`CLAUDE.md`, Checks).
- Each run costs real money and uses the user's rate limit; `--case` while building.
- The `llm` judge can be noisy; prefer free graders, keep criteria concrete.
- Machines whose `git` or `python3` is Xcode's or a shim need a real one first on PATH.
- Seen in the runs, not fixed here: `trailers.py` finds no session in a headless run, so commits
  made in an eval lack the `AI-Model` and `AI-Tools-Invoked` trailers.
