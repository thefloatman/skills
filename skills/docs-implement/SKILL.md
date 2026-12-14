---
name: docs-implement
description: Commit approved documents - check each acceptance criterion (or the request) against the files docs-review approved, then run floatman:implement to stage and commit them on the work branch. Use when the user asks for floatman docs-implement [ticket-id | request], or from loop-docs after docs-review approves. Do not use before docs-review approves the files.
---

# Docs implement

Questions and stops: [ask.md](reference/ask.md). Harness terms: [harness.md](reference/harness.md).

**Input:** a ticket or `docs/` branch, documents approved by docs-review in this conversation.
**Leaves:** one new commit on that branch with the approved documents; each acceptance criterion
marked met or not met.

## Steps

1. No docs-review approval for these files: stop and run `docs-review` on them.
2. Run `floatman:implement` with:
   - **Approved input:** the approved files (and any diagrams docs-visuals added).
   - **Build rule:** nothing to build; the documents are written. Check each acceptance criterion,
     or the request, against them and quote the section that meets it. Check every relative link
     points to a file that exists. A criterion the documents miss, or a broken link, is wrong input:
     implement stops before it commits.
   - **Commit title:** `<id or docs>: <document>`.
   implement missing: stage those files and run `floatman:commit` yourself (it asks yes or no)
   ([harness.md, Missing skills](reference/harness.md#missing-skills)).
3. implement returns a wrong-input reason: go back to `docs-write` with it.

End with implement's report: commit hash, files, each criterion with its section.
