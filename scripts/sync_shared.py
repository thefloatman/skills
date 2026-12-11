#!/usr/bin/env python3
"""Copy the files in shared/ into each skill that links them, so every skill works when
installed alone (`npx skills add ...@<skill>` copies one skill folder).

A skill needs shared/<path> when one of its Markdown files links <skill>/reference/<path>.
Shared files that link each other (grilling.md -> ask.md) come along. EXTRA lists other copies,
in order: (source, destination), repo-relative.

    python3 scripts/sync_shared.py              # write the copies
    python3 scripts/sync_shared.py --check      # exit 1 when a copy is missing or differs
    python3 scripts/sync_shared.py --self-test
"""
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

EXTRA = [
    ("shared/GLOSSARY.md", "skills/pm-init-project/templates/docs/GLOSSARY.md"),
    ("shared/qa", "skills/pm-init-project/templates/docs/qa"),
    # pm-upgrade-project checks a project against pm-init-project's templates
    ("skills/pm-init-project/templates", "skills/pm-upgrade-project/reference/templates"),
]
LINK = re.compile(r"\]\(([^)#\s]+)")
# flow runs the loops, so it needs every skill installed and may read their SKILL.md
CROSS_OK = {"flow"}


def links(path: Path) -> list[Path]:
    """Local link targets of one Markdown file, resolved against its folder."""
    out = []
    for target in LINK.findall(path.read_text()):
        if not target.startswith(("http", "/", "mailto:")):
            out.append(Path(os.path.normpath(path.parent / target)))
    return out


def shared_names(root: Path) -> set[str]:
    """Top-level names in shared/: files, and folders copied whole (qa)."""
    return {p.name for p in (root / "shared").iterdir()}


def needed(root: Path, skill: Path) -> set[str]:
    """Shared names this skill links into its own reference/ folder, plus what they link."""
    names, ref = shared_names(root), skill / "reference"
    want = set()
    for md in skill.rglob("*.md"):
        for t in links(md):
            try:
                rel = t.relative_to(ref)
            except ValueError:
                continue
            if rel.parts and rel.parts[0] in names:
                want.add(rel.parts[0])
    todo = list(want)
    while todo:  # shared files that link other shared files
        src = root / "shared" / todo.pop()
        for md in ([src] if src.is_file() else src.rglob("*.md")):
            for t in links(md):
                try:
                    rel = t.relative_to(root / "shared")
                except ValueError:
                    continue
                if rel.parts and rel.parts[0] in names and rel.parts[0] not in want:
                    want.add(rel.parts[0])
                    todo.append(rel.parts[0])
    return want


def plan(root: Path) -> list[tuple[Path, Path]]:
    """(source, destination) pairs: one per copy."""
    pairs = []
    for skill in sorted(p for p in (root / "skills").iterdir() if (p / "SKILL.md").exists()):
        for name in sorted(needed(root, skill)):
            pairs.append((root / "shared" / name, skill / "reference" / name))
    pairs += [(root / src, root / dst) for src, dst in EXTRA]
    return pairs


def cross_links(root: Path) -> list[str]:
    """Links from one skill into another skill's folder (it would break when installed alone)."""
    out = []
    skills = root / "skills"
    for md in sorted(skills.rglob("*.md")):
        own = md.relative_to(skills).parts[0]
        if own in CROSS_OK:
            continue
        for t in links(md):
            try:
                other = t.relative_to(skills).parts[0]
            except ValueError:
                continue
            if other != own:
                out.append(f"{md.relative_to(root)} links into skills/{other}/")
    return out


def files(path: Path) -> dict[str, bytes]:
    if path.is_file():
        return {"": path.read_bytes()}
    if not path.is_dir():
        return {}
    return {str(p.relative_to(path)): p.read_bytes() for p in sorted(path.rglob("*")) if p.is_file()}


def run(root: Path, check: bool) -> list[str]:
    """Write the copies, or with check list the ones that are missing or differ."""
    problems = cross_links(root) if check else []
    for src, dst in plan(root):
        if files(src) == files(dst):
            continue
        if check:
            problems.append(f"{dst.relative_to(root)} differs from {src.relative_to(root)}")
            continue
        if not src.exists():
            continue  # self-test trees leave some EXTRA sources out
        if dst.is_dir():
            shutil.rmtree(dst)
        dst.parent.mkdir(parents=True, exist_ok=True)
        (shutil.copytree if src.is_dir() else shutil.copyfile)(src, dst)
    return problems


def self_test() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "shared/qa").mkdir(parents=True)
        (root / "shared/ask.md").write_text("# Ask\n")
        (root / "shared/grilling.md").write_text("See [ask.md](ask.md).\n")
        (root / "shared/GLOSSARY.md").write_text("# Glossary\n")
        (root / "shared/qa/README.md").write_text("# QA\n")
        for name, body in {
            "a": "[g](reference/grilling.md)",
            "b": "nothing shared, [x](https://example.com)",
            "c": "[qa](reference/qa/)",
            "pm-init-project": "",
        }.items():
            (root / "skills" / name).mkdir(parents=True)
            (root / "skills" / name / "SKILL.md").write_text(body + "\n")
        assert needed(root, root / "skills/a") == {"grilling.md", "ask.md"}, needed(root, root / "skills/a")
        assert needed(root, root / "skills/b") == set()
        assert needed(root, root / "skills/c") == {"qa"}
        assert run(root, check=True), "missing copies must be reported"
        (root / "skills/b/SKILL.md").write_text("[x](../a/SKILL.md)\n")
        assert cross_links(root) == ["skills/b/SKILL.md links into skills/a/"], cross_links(root)
        (root / "skills/b/SKILL.md").write_text("nothing shared\n")
        run(root, check=False)
        assert (root / "skills/a/reference/ask.md").read_text() == "# Ask\n"
        assert (root / "skills/c/reference/qa/README.md").exists()
        assert (root / "skills/pm-init-project/templates/docs/GLOSSARY.md").exists()
        assert not (root / "skills/b/reference").exists()
        assert run(root, check=True) == []
        (root / "skills/a/reference/ask.md").write_text("edited\n")
        assert run(root, check=True) == ["skills/a/reference/ask.md differs from shared/ask.md"]
    print("self-test ok")


def main() -> int:
    if "--self-test" in sys.argv:
        self_test()
        return 0
    root = Path(__file__).resolve().parent.parent
    problems = run(root, check="--check" in sys.argv)
    for p in problems:
        print(p, file=sys.stderr)
    if problems:
        print("copies: run python3 scripts/sync_shared.py (edit shared/, never a copy); "
              "links into another skill: copy the file into shared/ or call the skill by name",
              file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
