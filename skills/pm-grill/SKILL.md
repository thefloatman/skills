---
name: pm-grill
description: Grill the user about an idea, plan or design in rounds of questions with recommended answers until every decision is settled, looking up facts instead of asking them, and record settled terms in the glossary and decisions worth a record as DRs. Use when the user asks for floatman pm-grill [idea | file], to "grill me", or to stress-test a plan.
argument-hint: "[idea | file]"
---

# Grill

Topic (optional): `$ARGUMENTS`

Rounds, glossary and DR rules: [grilling.md](../commit/reference/grilling.md).
Questions and stops: [ask.md](../commit/reference/ask.md).
`docs/` sits under the repo's floatman folder: [tickets.md, Floatman folder](../pm-ticket-pick/reference/tickets.md#floatman-folder).

**Input:** an idea, a plan or a doc file. Nothing given: ask what to grill.
**Leaves:** a confirmed summary of the decisions. When terms or DR-worthy decisions were settled:
`docs/GLOSSARY.md` updated and DRs written, committed through `floatman:commit`. Nothing settled:
no file changes.

## Steps

1. **Read.** The topic (a file: read it), `docs/GLOSSARY.md`, and the specs and DRs it touches.
   Returns: the decision tree's first frontier.
2. **Grill** in rounds per grilling.md until the frontier is empty. Challenge and sharpen terms
   against the glossary as they come up.
3. **Summary.** The decisions, the terms settled, the DRs worth writing (grilling.md's three
   tests). Ask the user to confirm it per ask.md; changes: back to step 2.
4. **Write.** Nothing to record: end with the summary. Otherwise:
   - On `main`: `git switch -c docs/<slug>` first. Tree not clean: stop and show it.
   - Terms into `docs/GLOSSARY.md` (none yet: copy the
     [template](../pm-init-project/templates/docs/GLOSSARY.md)). DRs from `docs/DR/TEMPLATE.md`.
   - Run `floatman:docs-review` on the DRs (the summary already approved the terms).
   - Stage only these files and run `floatman:commit` (it asks yes or no).
   - The topic was an idea to build: offer `floatman:pm-ticket-creation` with the summary.

End with: the decisions, files written, and the next step.
