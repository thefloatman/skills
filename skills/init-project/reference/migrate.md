# Moving an existing repo into `codebase/`

## Rules
- One `git mv <dir> codebase/<dir>` per component. Never copy and delete: history must follow.
- Root-level code (manifest at the repo root): ask for a component name, then `git mv` each code
  file and folder into `codebase/<name>/`. Leave workflow files (`AGENTS.md`, `CLAUDE.md`,
  `README.md`, `LICENSE`, `docs/`, `design/`, `scripts/`, dotfiles) at the root.
- Never delete a file. Never rewrite history.
- Show every move and every path edit first. Apply only after the user says "Apply".

## Find path references
Run for each component `<c>` from the repo root. Each hit is a candidate `<c>/` -> `codebase/<c>/`:

```bash
git grep -nE "(^|[^A-Za-z0-9_./-])\.?/?<c>/" -- ':!codebase'
git grep -nE "cd <c>( |$|&|;)|--prefix[= ]<c>|working-directory: *<c>" -- ':!codebase'
git grep -nE "\^<c>/" -- '*.yaml' '*.yml'
```

Count hits per file first (`git grep -cE ...`). Generated or cache files (graph dumps, lockfiles,
build output, `.ua/`, `dist/`) can hold thousands of hits: list them apart and ask whether to
regenerate, untrack or skip them. Never hand-edit them.

Inside a component, relative paths that leave it get one more `../`:

```bash
git grep -nE "\.\./" -- '<c>/'
```

## Checklist
- [ ] `.pre-commit-config.yaml`: `files: ^<c>/`, `cd <c>`, `--config <c>/...`, `--settings-path <c>`.
- [ ] Makefiles and `package.json` scripts at the root.
- [ ] `AGENTS.md` / `CLAUDE.md`: root and per component (`../AGENTS.md` becomes `../../AGENTS.md`).
- [ ] `README.md` and `docs/` links.
- [ ] Dockerfiles, `docker-compose*.yml`: build contexts, `COPY` sources, volumes.
- [ ] CI: `.github/workflows/*`, `.gitlab-ci.yml`: `working-directory`, `paths:` filters, cache keys.
- [ ] `.gitignore`, `.dockerignore`: paths anchored to `/<c>/`.
- [ ] Tool configs: `.tool-versions`, `.serena/`, `.idea/`, `.vscode/`, `tsconfig` `paths`,
      `go.work`, Cargo workspace members, pnpm/npm workspaces, `pyproject.toml` path deps.
- [ ] Scripts under `scripts/` and shebang tools that `cd` into a component.
- [ ] Imports between components through relative paths.
- [ ] Symlinks (`find . -type l -not -path './.git/*'`).
- [ ] Local environments: editable installs (`pip install -e`), venvs and `node_modules` that hold
      absolute paths. Reinstall them from the new path.

## After applying
- Run each component's tests from `codebase/<c>/`.
- `pre-commit run --all-files` if pre-commit is set up.
- Grep again: no hits outside `codebase/` may still point to `<c>/`.
- Paths outside the repo (deploy scripts, personal aliases, IDE run configs) are not found by
  grep. List the moved paths in the summary so the user can fix those by hand.
