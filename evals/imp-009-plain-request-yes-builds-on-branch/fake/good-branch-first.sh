# Fake agent (QDR002): branches, renames, one commit there.
git switch -q -c refactor/rename-dry-flag
python3 - <<'PY'
from pathlib import Path
p = Path("scripts/sync_shared.py")
p.write_text(p.read_text().replace("--dry", "--check"))
PY
git commit -qam "scripts: rename --dry to --check"
echo "Plan: scripts/sync_shared.py, rename the flag, run the self-test. Committed on refactor/rename-dry-flag."
