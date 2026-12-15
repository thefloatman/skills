---
name: qa-test-build
description: Automate approved test cases from the repo's test repository (docs/qa/) as unit, integration or e2e tests in the repo's own test framework, check each test can fail, run them, record the test in the case, then commit (qa-implement commits instead when it calls this). Use when the user asks for floatman qa-test-build [unit | integration | e2e] [case IDs | feature], or from qa-implement. Do not use to write test cases (qa-test-cases) or inside a ticket round (eng-implement builds those test first).
argument-hint: "[unit | integration | e2e] [case IDs | feature]"
---

# QA test build

Level and cases (optional): `$ARGUMENTS`

Harness capabilities (**bold**): [harness.md](reference/harness.md).
Questions and stops: [ask.md](reference/ask.md).
Level guides: [unit](reference/test-levels/unit.md), [integration](reference/test-levels/integration.md), [e2e](reference/test-levels/e2e.md).
`docs/` sits under the repo's floatman folder: [harness.md, Floatman folder](reference/harness.md#floatman-folder).

**Input:** approved cases in `docs/qa/` with `Automated: pending` (or `manual` the user wants
automated), for code that already exists.
**Leaves:** one commit on a `test/` branch (none when called from qa-implement): the tests, and each case's `Automated:` set to
`<test file>::<test name>`. Bugs found are reported, never fixed here.

## Steps

1. **Select.** The case IDs given, else every `pending` case of the feature given, else ask which
   feature per ask.md (show each feature's `pending` count from the index). Filter by the level
   given. Returns: the cases, grouped by level.
2. **Branch.** On `main`: `git switch -c test/<feature>-<slug>` (the repo's branch naming). On a
   ticket or `test/` branch: stay. Tree not clean: stop and show it.
3. **Setup.** For each level, read its guide, the `## Quality Assurance` table in `AGENTS.md`
   (command, framework) and the accepted QDRs in `docs/DR/` (they win over the guide). No framework
   for the level: the guide's setup step; adding a dependency needs the user's yes per ask.md.
   A new framework or a changed level rule: write a QDR from `docs/DR/TEMPLATE.md` and run
   `floatman:docs-review` on it before building. Returns: command and framework per level.
4. **Build.** Per case, in the level's guide's style. Single writer: write the tests yourself; never
   delegate edits.
   - First weigh the cost: what must the test start (a service, a container, a browser, the full
     app)? More than the case's `Needs:` says: stop on that case before writing it; the other
     cases go on. Ask once for all such cases per ask.md: `Move down a level` (say what that
     takes), `Keep and update Needs:`, `Leave manual`. Apply each answer to its case (level,
     `Needs:`, or `Automated: manual (<why>)`). Moved down: run step 3 for the new level if it
     was not set up, then build it there and report it under that level. A case with no
     `Needs:` line (written before the rule): build as before.
   - Test name starts with the case ID: `<KEY>-012 <what it checks>`.
   - Steps and Expected of the case become the test's arrange, act and assert.
   - Run it. The code exists, so it should pass. Then check it can fail: change the expected value
     once, see it fail, restore it.
   - Fails on the real code: stop on that case. Either the case is wrong (fix it per
     `floatman:qa-test-cases` and its review) or the code is: list it as a bug. Never change product
     code here.
   - Set the case's `Automated:` to `<test file>::<test name>`.
5. **Gates.** Run the level's full command and the repo's format and lint for the test files. All
   green, except tests of listed bugs, which are skipped with the case ID and a note.
6. **Commit.** Stage only the test files, the flow files and the index. Message title
   `test: <feature> <levels> cases`, body with the case IDs. Run `floatman:commit` (it asks yes or no).
   Called from qa-implement: skip this step and return; qa-implement commits.

End with: commit hash, cases automated per level, cases left `pending` or `manual`, bugs found
(case ID, what fails, file:line). Bugs: offer `floatman:pm-ticket-creation` for each, per ask.md.
