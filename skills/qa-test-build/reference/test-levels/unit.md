# Unit tests

For one function, class or module in isolation: logic, rules, edge values.

Covers edge cases, math, validation rules and isolated logic. Dependency level: none (faked
or stubbed); its case has `Needs: none`.

- **Where:** next to the code the way the repo already does it (same folder, `tests/`, `__tests__/`).
  None yet: the language's default (`*_test.go`, `test_*.py`, `*.test.ts`).
- **Command:** the component's test command in `AGENTS.md`; the `unit` row of `## Quality Assurance`
  when it differs.
- **Boundaries:** fake only what crosses a process boundary (network, clock, random, file system).
  Never mock the code under test or its plain helpers.
- **Assert behavior:** inputs and outputs, not which internal function was called.
- **One case, one test,** table-driven when a case lists several values.
- **Fast:** no sleeps, no real network; the whole unit suite runs in seconds.
- **Setup:** no framework: use the language's built-in one (`go test`, `unittest`, `node:test`)
  before proposing a library.
