---
name: setup-floatman-skills
description: Getting started with floatman - check the tools the skills use (git, python3, Plannotator, npx and Chrome for Mermaid, git-bug or a design tool when the repo picks one), report what is missing and what falls back to the chat, and install only what the user says yes to. Run once per machine, before pm-init-project. Use when the user asks for floatman setup-floatman-skills.
disable-model-invocation: true
---

# Setup floatman skills

Harness capabilities (**bold**) and terms: [harness.md](../commit/reference/harness.md).
Questions and stops: [ask.md](../commit/reference/ask.md).

**Input:** none. Run once per machine; per repo setup is `pm-init-project`.
**Leaves:** a table of what is installed and what falls back, and only the installs the user said
yes to. Never changes a repo.

## Steps

1. **Check.** Run each check; none of them installs anything.
   | Tool | Check | Needed for | Without it |
   |---|---|---|---|
   | git | `git --version` | Every skill | Stop: floatman needs git |
   | python3 | `python3 --version` | Commit trailers, session notes, frame export | `AI-Harness: unknown` trailers, no notes |
   | Plannotator | a `plannotator` tool, or `command -v plannotator` | Inbox, doc and code review in the browser | Questions and reviews in the chat |
   | npx | `command -v npx` | Mermaid render check (`docs-visuals`) | Render check skipped |
   | git-bug | `command -v git-bug` | `Ticket platform: git-bug` only | Pick another platform in `pm-init-project` |
   | OpenPencil | `command -v op` | `Design tool: openpencil` only | Pick another design tool in `design-init` |
   Also note the harness: a subagent tool (**delegate-read**) or not.
   Returns one row per tool: found (with version) or missing.
2. **Report.** Show the table: found, missing, and what each missing tool falls back to
   ([harness.md](../commit/reference/harness.md)). Nothing missing: say so, point to
   `pm-init-project`, stop.
3. **Ask.** Ask per ask.md which missing tools to install (a pick, several allowed), with each
   tool's install link from the README's Requirements. Recommended: Plannotator. git-bug and
   OpenPencil only when the user plans to use them. No pick: stop, the fallbacks apply.
4. **Install.** For each picked tool, follow its official install page; show the exact command and
   run it only after the user's yes per ask.md. Never use `sudo` without saying so first. A failed
   install: report the output and go on with the next tool.
   Returns the installed tools.
5. **Verify.** Rerun step 1's check for each installed tool. Summarize in two lines: what works
   now, what still falls back. Next step: `/floatman:pm-init-project` in each repo.
