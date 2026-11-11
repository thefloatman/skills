# git-bug cheatsheet for the ticket skills

## Which command
- `GB` below means: `scripts/gb` if the repo has it (worktree-safe wrapper), else `git-bug`.
- New CLI has `GB bug --help`. Old CLI (no `bug` subcommand) uses the forms in the right column.

| Action | New CLI | Old CLI |
|---|---|---|
| List open, oldest first, JSON | `GB bug status:open --by creation -f json` | `GB ls status:open sort:creation-asc` |
| New ticket (file: title, blank line, body) | `GB bug new -F <file> --non-interactive` | `GB add -F <file>` |
| Show ticket | `GB bug show <id>` | `GB show <id>` |
| One field | `GB bug show <id> --field labels` | `GB show <id> --field labels` |
| Comments | `GB bug comment <id>` | in `GB show <id>` |
| Edit title | `GB bug title edit <id> -t "..." --non-interactive` | `GB title edit <id> -t "..."` |
| Edit body (`#0` comment ID from show) | `GB bug comment edit <comment-id> -F <file> --non-interactive` | `GB comment edit <comment-id> -F <file>` |
| Add comment | `GB bug comment new <id> -m "..." --non-interactive` | `GB comment add <id> -m "..."` |
| Add label | `GB bug label new <id> in-progress` | `GB label add <id> in-progress` |
| Remove label | `GB bug label rm <id> in-progress` | `GB label rm <id> in-progress` |
| Close | `GB bug status close <id>` | `GB status close <id>` |
| Push | `GB push <remote>` | `GB push <remote>` |
| Push, SSH auth fails | `git push <remote> 'refs/bugs/*:refs/bugs/*' 'refs/identities/*:refs/identities/*'` | same |

JSON list: each item has `human_id`, `title`, `status`, `labels`, `create_time.timestamp`.

## Writing as Claude
Every write (label, comment, close) runs under the Claude identity, then switches back:
```bash
GB user show --field id      # remember the user's identity id
GB user                      # list identities; find the one named claude
GB user adopt <claude-id>
# ... writes ...
GB user adopt <user-id>
```
No `claude` identity: write as the current user and say so. Always switch back, even after an error.
If the repo's `AGENTS.md` lists the identity ids, use those.

## Workflow labels
- `in-progress`: ticket is being worked on. Set by ticket-pick, removed by ticket-ship.
- `blocked`: skip in ticket-pick.
- Both are free-form and appear on first use. They are not `type:` or `story:` labels.

## Branch name
Repo `AGENTS.md` / `CLAUDE.md` rule wins (e.g. `<type>/<id>-<slug>` from the `type:` label).
No repo rule: `ticket/<id>-<slug>`. Slug: 2-4 lowercase kebab-case words from the title.
