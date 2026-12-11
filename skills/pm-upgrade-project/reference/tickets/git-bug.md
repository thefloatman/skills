# git-bug adapter

Operations and concepts: [tickets.md](tickets.md). `Ticket platform: git-bug` (or no such line).

## Which command
- `GB` below means: `scripts/gb` if the repo has it (worktree-safe wrapper), else `git-bug`.
- New CLI has `GB bug --help`. Old CLI (no `bug` subcommand) uses the forms in the right column.

## Concepts
- ID: the 7-char `human_id`.
- `type:`, `subset:`, `story:`, components, `in-progress`, `blocked`: plain labels with those names
  (`type:bug`, `story:checkout`, `in-progress`). Free-form; they appear on first use.
- Open / closed: `status:open` / `status:closed`.

## Operations

| Operation | New CLI | Old CLI |
|---|---|---|
| **list-open** (JSON) | `GB bug status:open --by creation -f json` | `GB ls status:open sort:creation-asc` |
| **list-closed** (JSON) | `GB bug status:closed -f json` | `GB ls status:closed` |
| **show** | `GB bug show <id>` | `GB show <id>` |
| One field | `GB bug show <id> --field labels` | `GB show <id> --field labels` |
| **comments** | `GB bug comment <id>` | in `GB show <id>` |
| **next-number** | `GB bug -f json` (all statuses), max of `TICKET(\d+)` at the start of `title`, plus 1 | same, `GB ls` |
| **create** (file: title, blank line, body) | `GB bug new -F <file> --non-interactive`, then **label-add** | `GB add -F <file>` |
| **edit** title | `GB bug title edit <id> -t "..." --non-interactive` | `GB title edit <id> -t "..."` |
| **edit** body (`#0` comment ID from show) | `GB bug comment edit <comment-id> -F <file> --non-interactive` | `GB comment edit <comment-id> -F <file>` |
| **comment** | `GB bug comment new <id> -m "..." --non-interactive` (or `-F <file>`) | `GB comment add <id> -m "..."` |
| **label-add** | `GB bug label new <id> <label> ...` | `GB label add <id> <label> ...` |
| **label-rm** | `GB bug label rm <id> <label> ...` | `GB label rm <id> <label> ...` |
| **start** | **label-add** `in-progress` | same |
| **close** | **comment**, **label-rm** `in-progress`, then `GB bug status close <id>` | `GB status close <id>` |
| **sync** | `GB push <remote>` | `GB push <remote>` |
| **sync**, SSH auth fails | `git push <remote> 'refs/bugs/*:refs/bugs/*' 'refs/identities/*:refs/identities/*'` | same |

JSON list: each item has `human_id`, `title`, `status`, `labels`, `create_time.timestamp`.
`bug new -F` takes the title from line 1 and ignores `-t`.
**sync** fails on SSH auth when git-bug's own SSH client can't use the key agent: use the git
push row, never forced.

## As Claude
Every write runs under the Claude identity, then switches back:
```bash
GB user show --field id      # remember the user's identity id
GB user                      # list identities; find the one named claude
GB user adopt <claude-id>
# ... writes ...
GB user adopt <user-id>
```
No `claude` identity: write as the current user and say so. Always switch back, even after an error.
If the repo's `AGENTS.md` lists the identity ids, use those.

## Setup (pm-init-project)
- `git-bug version` fails: tell the user to install it (`brew install git-bug`) and skip setup.
- Copy `scripts/gb` (the file `gb` next to this adapter in floatman's `tickets/` folder) to the repo, then `chmod +x scripts/gb`.
- User identity: `scripts/gb user show --field id`. None: ask the user's name and email, then
  `scripts/gb user new -n <name> -e <email> --non-interactive` and `scripts/gb user adopt <id>`.
- Claude identity: `scripts/gb user` lists it. Missing:
  `scripts/gb user new -n claude -e claude@anthropic.com --non-interactive`.
  Then `scripts/gb user adopt <user-id>`: only the first identity in a repo is adopted on creation.
- The user identity must be active at the end.

## AGENTS.md block
pm-init-project writes this under `## Task Tracking` (7-char identity IDs filled in):

```markdown
Ticket platform: git-bug

- Claude acts as git-bug identity `claude` (`claude@anthropic.com`).
- Run git-bug through `scripts/gb` (same arguments, e.g. `scripts/gb bug`). Plain `git-bug`
  fails in worktrees: `core.repositoryformatversion does not support extension: worktreeconfig`.
- Switch identity before creating or editing tickets: `scripts/gb user adopt {{claude_id}}`,
  then switch back to the user's identity when done: `scripts/gb user adopt {{user_id}}`.
- `type:`, `subset:`, `story:` and component values are git-bug labels.
- Ticket data is pushed separately: `scripts/gb push <remote>`.
```
