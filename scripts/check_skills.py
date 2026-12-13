#!/usr/bin/env python3
"""Static checks of the implement skill wiring: the IMP cases in docs/qa/implement/build-a-plan.md
that need no agent run. Each check is named after its case ID and returns its problems.

    python3 scripts/check_skills.py              # check the repo, exit 1 on a problem
    python3 scripts/check_skills.py --self-test  # prove each check can fail, then check the repo
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# implement must not know any domain (ADR002)
DOMAIN_WORDS = re.compile(
    r"\b(engineering|design|docs|qa|pm|subset|eng-implement|red-green-refactor)\b", re.I)
LOOPS = {"loop-engineering": "eng-implement", "loop-design": "design-implement",
         "loop-docs": "docs-implement", "loop-qa": "qa-implement", "loop-pm": "pm-implement"}
LISTED = ["implement", "eng-implement", "design-implement", "docs-implement", "qa-implement",
          "pm-implement"]


def imp_004(root: Path) -> list[str]:
    text = (root / "skills/implement/SKILL.md").read_text()
    return [f"skills/implement/SKILL.md names '{m}'" for m in sorted(set(DOMAIN_WORDS.findall(text)))]


def imp_005(root: Path) -> list[str]:
    out = []
    for loop, skill in LOOPS.items():
        text = (root / "skills" / loop / "SKILL.md").read_text()
        if f"`{skill}`" not in text:
            out.append(f"skills/{loop}/SKILL.md does not call `{skill}`")
        if re.search(r"^\s*\d+\.\s+Stage .*floatman:commit", text, re.M):
            out.append(f"skills/{loop}/SKILL.md stages and commits on its own")
    return out


def imp_007(root: Path) -> list[str]:
    text = (root / "shared/harness.md").read_text()
    return [] if re.search(r"^\| `implement` \| .+ \|$", text, re.M) else [
        "shared/harness.md Missing skills has no `implement` row"]


def imp_008(root: Path) -> list[str]:
    out = [f"{doc} does not list `{name}`" for doc in ("README.md", "CLAUDE.md")
           for name in LISTED if not re.search(rf"`{name}(?![\w-])", (root / doc).read_text())]
    sync = root / "scripts/sync_shared.py"
    if sync.exists() and subprocess.run([sys.executable, str(sync), "--check"],
                                        capture_output=True).returncode:
        out.append("scripts/sync_shared.py --check fails")
    return out


CHECKS = {
    "IMP-004 implement names no domain": imp_004,
    "IMP-005 each loop commits through its domain implement skill": imp_005,
    "IMP-007 harness has an implement fallback": imp_007,
    "IMP-008 README and CLAUDE.md list the implement skills": imp_008,
}


def run(root: Path) -> list[str]:
    out = []
    for name, check in CHECKS.items():
        try:
            out += [f"{name}: {p}" for p in check(root)]
        except OSError as e:
            out.append(f"{name}: {e.filename} missing")
    return out


def self_test() -> None:
    """Each check passes on a minimal good tree and fails when its rule is broken."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        files = {
            "skills/implement/SKILL.md": "Build the approved input with the caller's build rule.\n",
            "shared/harness.md": "| `implement` | Build, check, commit. |\n",
            "README.md": " ".join(f"`{n}`" for n in LISTED) + "\n",
            "CLAUDE.md": " ".join(f"`{n}`" for n in LISTED) + "\n",
        }
        for loop, skill in LOOPS.items():
            files[f"skills/{loop}/SKILL.md"] = f"1. `{skill}` with the ticket.\n"
        for path, body in files.items():
            (root / path).parent.mkdir(parents=True, exist_ok=True)
            (root / path).write_text(body)
        assert run(root) == [], run(root)
        breaks = {
            imp_004: ("skills/implement/SKILL.md", "Write the test first, red-green-refactor.\n"),
            imp_005: ("skills/loop-qa/SKILL.md", "1. Stage the files; run `floatman:commit`.\n"),
            imp_007: ("shared/harness.md", "| `commit` | git commit. |\n"),
            imp_008: ("CLAUDE.md", "`implement-x` only\n"),
        }
        for check, (path, body) in breaks.items():
            good = (root / path).read_text()
            (root / path).write_text(body)
            assert check(root), f"{check.__name__} must fail on: {body.strip()}"
            (root / path).write_text(good)
        (root / "shared/harness.md").unlink()
        assert run(root) == ["IMP-007 harness has an implement fallback: "
                             f"{root / 'shared/harness.md'} missing"], run(root)
        (root / "skills/loop-qa/SKILL.md").write_text("1. Stage the files; run `floatman:commit`.\n")
        assert imp_005(root) == ["skills/loop-qa/SKILL.md does not call `qa-implement`",
                                 "skills/loop-qa/SKILL.md stages and commits on its own"], imp_005(root)
    problems = run(Path(__file__).resolve().parent.parent)
    assert not problems, "\n".join(problems)
    print("self-test ok")


def main() -> int:
    if "--self-test" in sys.argv:
        self_test()
        return 0
    problems = run(Path(__file__).resolve().parent.parent)
    for p in problems:
        print(p, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
