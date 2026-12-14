---
name: pm-implement
description: Commit an approved story spec - check the spec, the glossary and any DRs docs-review approved, then run floatman:implement to stage and commit them on the spec branch. Use when the user asks for floatman pm-implement [story], or from loop-pm after pm-spec is approved. Do not use before docs-review approves the spec.
---

# PM implement

Questions and stops: [ask.md](reference/ask.md). Harness terms: [harness.md](reference/harness.md).

**Input:** a `docs/<story>-spec` branch, the spec approved by docs-review (pm-spec's verdict in
this conversation), plus the glossary terms and DRs written with it.
**Leaves:** one new commit on the spec branch with the spec, the glossary and the DRs.

## Steps

1. No approved spec: stop and run `pm-spec`.
2. Run `floatman:implement` with:
   - **Approved input:** `docs/specs/<story>/product.md`, `docs/GLOSSARY.md` and the new DRs.
   - **Build rule:** nothing to build; the spec is written. Check the spec has every section of its
     template and that each open question is either answered or listed as open.
   - **Commit title:** `docs: <story> spec`.
   implement missing: stage those files and run `floatman:commit` yourself (it asks yes or no)
   ([harness.md, Missing skills](reference/harness.md#missing-skills)).

End with implement's report: commit hash, files.
