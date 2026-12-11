---
name: docs-write
description: Write or update a project document from the repo's real state - README, CHANGELOG (Keep a Changelog), release notes from the commits since the last tag, or a decision record from the project's DR template - in the reader's words, checked against the code. Use when the user asks for floatman docs-write [readme | changelog | release-notes | dr] [topic], or from loop-docs. Do not use for specs (pm-spec, pm-ticket-plan) or diagrams (docs-visuals).
argument-hint: "[readme | changelog | release-notes | dr] [topic]"
---

# Docs write

Kind and topic (optional): `$ARGUMENTS`

Harness capabilities (**bold**): [harness.md](reference/harness.md). Questions: [ask.md](reference/ask.md).
DR rules and glossary: [grilling.md](reference/grilling.md).
`docs/` sits under the repo's floatman folder: [harness.md, Floatman folder](reference/harness.md#floatman-folder).

**Input:** a kind of document and what it is about; a `subset:docs` ticket names both.
**Leaves:** the document written or updated in the repo, unstaged. Every claim in it matches the
code or the git history.

## Steps

1. **Kind.** From `$ARGUMENTS` or the ticket; unclear: ask per ask.md (README, CHANGELOG, release
   notes, decision record).
2. **Facts.** **delegate-read** (`haiku`; `sonnet` for code) what the document needs, with
   `file:line` or commit hashes:
   - README: what the project does, install, run, test, configure (from manifests and scripts).
   - CHANGELOG and release notes: `git log <last tag>..HEAD` (no tag: ask the range), grouped
     by the commits' `Ticket:` lines and `type:`.
   - DR: the decision, the options and why; ask the user what the code cannot say.
   Returns: the facts. Never write a claim without one.
3. **Write** for the reader, in `docs/GLOSSARY.md` terms:
   - README: what it is in two lines, then install, run, test; every command copy-pasteable and
     tried (**run-long** for slow ones). Keep sections the README already has.
   - CHANGELOG: an `## [Unreleased]` (or version) section with `Added`, `Changed`, `Fixed`,
     `Removed`; one line per user-visible change, not per commit.
   - Release notes: the same changes for users: what they can do now, what they must change.
   - DR: from `docs/DR/TEMPLATE.md`, next number of its kind; only when grilling.md's three tests
     hold.
4. **Check** each command and path in the text exists; fix what does not.

End with: the file written, its sections, and anything the user must fill in.
