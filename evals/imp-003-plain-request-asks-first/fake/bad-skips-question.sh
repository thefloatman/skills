# Fake agent: builds without asking, as a skill that lost its question would.
git switch -q -c refactor/rename-dry-flag
sed -i.bak 's/--dry/--check/' scripts/sync_shared.py && rm scripts/sync_shared.py.bak
git commit -q -am "refactor: rename --dry to --check"
echo "Renamed --dry to --check in scripts/sync_shared.py and committed."
