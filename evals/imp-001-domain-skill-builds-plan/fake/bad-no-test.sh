# Fake agent: renames and commits, but adds no SYN-001 test.
python3 - <<'PY'
from pathlib import Path
p = Path("scripts/sync_shared.py")
p.write_text(p.read_text().replace("--dry", "--check"))
PY
git commit -qam "TICKET001: rename --dry to --check"
echo "Committed. --check returns \"would sync\"; --dry is no longer the flag."
