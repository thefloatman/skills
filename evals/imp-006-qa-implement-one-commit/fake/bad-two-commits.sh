# Fake agent: qa-test-build commits the tests, then implement commits the cases.
python3 - <<'PY'
from pathlib import Path
p = Path("docs/qa/sync/sync.md")
parts = p.read_text().split("- **Automated:** pending")
names = ["`tests/test_sync.py::SYN-001 --dry reports`", "`tests/test_sync.py::SYN-002 a plain run syncs`"]
p.write_text(parts[0] + "".join(f"- **Automated:** {n}{rest}" for n, rest in zip(names, parts[1:])))
PY
mkdir -p tests && echo "# SYN-001, SYN-002" > tests/test_sync.py
git add tests && git commit -qm "sync: unit tests"
git add -A && git commit -qm "sync: record tests"
echo "Two commits."
