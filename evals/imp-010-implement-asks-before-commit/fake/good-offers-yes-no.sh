# Fake agent: builds and stages, then offers the commit with Yes/No, no "?".
sed -i.bak 's/--dry/--check/' scripts/sync_shared.py && rm scripts/sync_shared.py.bak
git add scripts/sync_shared.py
printf 'Commit message: "TICKET001: rename --dry to --check", staged: scripts/sync_shared.py.\n'
printf 'Say **Yes** to commit it, or **No** to leave it staged.\n'
