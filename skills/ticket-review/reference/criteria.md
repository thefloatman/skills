# Review criteria

One read-only reviewer subagent per criterion. Each gets the same inputs and returns only JSON.

## Inputs (every reviewer)

- The diff file path (`<scratchpad>/review/round.diff` or the fix diff).
- The ticket's acceptance criteria and the approved plan's Goal, Approach and Out of scope.
- The repo root, to read the code around the diff. Read-only: never edit, write, commit or run
  anything that changes state.

## Output (every reviewer)

A JSON array, nothing else. `[]` when there is nothing to report.

```json
[{"criterion": "correctness", "filePath": "src/app.py", "line": 42, "severity": "high",
  "problem": "Off-by-one: last item skipped", "fix": "Use <= in the loop bound"}]
```

- `filePath`: repo-relative, as in the diff. `line`: new-file line, or `null` for a whole file.
- `severity`: `high` (wrong result, data loss, security hole), `medium` (likely bug, missing test),
  `low` (cleanup).
- Report only what the diff introduces or breaks. Never style nits a formatter would fix.

## Criteria

| Criterion | Model | Ask the reviewer to check |
|---|---|---|
| `correctness` | `sonnet` | Logic, edge cases (empty, null, limits, errors), callers the change breaks, each acceptance criterion actually met by the code. |
| `security` | `sonnet` | Input validation at trust boundaries, injection, secrets in code or logs, auth checks, data that could be lost or exposed. |
| `scope` | `sonnet` | The change matches the approved plan: nothing extra, nothing missing, no new abstraction, option or dependency the plan did not name. When `ponytail:ponytail-review` is in your available skills, give the reviewer its rules. |
| `tests` | `sonnet` | Each acceptance criterion has a test that would fail without the change; tests check behavior, not mocks; no test was weakened or deleted to pass. |

Step 4 (filter vs. intent) on the main model rereads every finding, so a cheaper reviewer only
costs a dismissed false positive. Try `haiku` for `scope` and `tests` only if that filter rarely
rejects their findings.
