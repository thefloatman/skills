# Test Repository

The source of truth for what the product must do. Manual testers run these cases; automated tests
point back to them by case ID. Code changes fast; this changes with it, in the same branch.

## Layout

```
docs/qa/
  README.md            this index
  TEMPLATE-flow.md     copy for a new flow file
  <feature>/           a stable area of the product (checkout, auth)
    <flow>.md          one path a user takes through it, as test cases
```

## Rules

- One folder per feature, one file per user flow. A use case is one test case in a flow file.
- Case ID: `<KEY>-<NNN>`, `<KEY>` from the table below. Next number: the highest in that feature
  plus 1. Never reused, never renumbered.
- Behavior removed: set the case to `deprecated`, never delete it.
- `Automated:` is `pending` (to build), `manual` (a person runs it, with why), or
  `<test file>::<test name>`. The test name starts with the case ID.
- Write and change cases with `floatman:qa-test-cases`; automate them with `floatman:qa-test-build`.

## Test pyramid

A good automated test covers a crucial case and is cheap to run. Few dependencies beat wide
coverage: most tests need nothing, some need a local service, few need the full stack.

| Test layer | What to cover | Dependency level |
|---|---|---|
| Unit | Edge cases, math, validation rules, isolated logic. | None (faked or stubbed) |
| Integration / API | Service communication, database queries, contract checks. | Low (test containers, local database) |
| E2E | Only the crucial happy paths (sign up, checkout, the core workflow). | High (full stack) |

- **Priority** decides what is automated. P1: crucial (a core flow, or a rule whose failure stops
  the product), always automated. P2: important, not core; unit or integration only, never e2e.
  P3: nice to check; written with `Automated: manual (P3)`.
- **Level:** the lowest layer that proves the behavior.
- **Crucial flow:** a flow whose main-path case is P1. Only a crucial flow gets an e2e test, at
  most one e2e per flow, on its main path.
- `Needs:` on each new automated case: what its test needs to run, in plain words (`none`,
  `postgres container`, `full stack + browser`). Unit: `none`. Cases written before this rule
  may have no `Needs:` line.

## Features

| Feature | Key | Flows |
|---------|-----|-------|
| implement | IMP | [build-a-plan](implement/build-a-plan.md) |
| evals | EVL | [run-cases](evals/run-cases.md) |
| qa-skills | QAS | [write-cases](qa-skills/write-cases.md) |
| install | INS | [native-install](install/native-install.md) |
| hooks | HOOK | [terminal-notice](hooks/terminal-notice.md) |
| quick-flow | QFL | [run-a-request](quick-flow/run-a-request.md) |
| flow | FLW | [run-a-lite-request](flow/run-a-lite-request.md), [choose-full-or-lite](flow/choose-full-or-lite.md) |
