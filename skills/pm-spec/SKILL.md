---
name: pm-spec
description: Turn an idea or a grilled summary into a story-level product spec - problem, users, scope, user flows, acceptance outline, open questions - in docs/specs/<story>/product.md, approved through docs-review, before it is split into tickets. Use when the user asks for floatman pm-spec [idea | summary file], or from loop-pm. Do not use for one ticket's spec (pm-ticket-plan writes those).
argument-hint: "[idea | summary file]"
---

# Spec

Idea or summary (optional): `$ARGUMENTS`

Harness capabilities (**bold**), project files and missing skills: [harness.md](reference/harness.md).
Questions and stops: [ask.md](reference/ask.md). Rounds and glossary: [grilling.md](reference/grilling.md).
`docs/` sits under the repo's floatman folder: [harness.md, Floatman folder](reference/harness.md#floatman-folder).

**Input:** an idea, or the confirmed summary of a `pm-grill` session.
**Leaves:** an approved `docs/specs/<story>/product.md` (and `tech.md` when the "how" is a real
choice), the `story:` it belongs to listed in `AGENTS.md`. No tickets, no code. Not committed:
loop-pm commits it, or the user does.

## Steps

1. **Read.** The idea or summary, `AGENTS.md` (stories, components), `docs/GLOSSARY.md`, the specs
   and DRs it touches. **delegate-read** (`sonnet`) the code areas it changes: what exists today,
   with `file:line`. Returns: what is known and what is open.
2. **Gaps.** Anything only the user can decide (scope, users, priorities): grill it in rounds per
   grilling.md. Never guess scope.
3. **Story.** Pick the `story:` (epic) it belongs to, or propose a new one; a new story needs the
   user's yes and a line in `AGENTS.md`. Folder: `docs/specs/<story>/` (the story name, kebab-case).
4. **Write** `product.md` from the project's `docs/specs/TEMPLATE-product.md`:
   - Problem, users and goals, scope (in and out), user flows with their screens and states,
     an acceptance outline in Given-When-Then, open questions, and the terms it settles.
   - Run `floatman:docs-visuals` on it (a user-flow diagram).
   - `tech.md` only when the "how" is a choice a later reader would ask about.
5. **Approve.** `floatman:docs-review` on the files. `changes requested`: revise, review again.
   Settled terms go into `docs/GLOSSARY.md`, reviewed with the spec.

End with: the spec path, the story, and the next step (`floatman:pm-ticket-split` on it).
