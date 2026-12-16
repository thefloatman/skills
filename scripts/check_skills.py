#!/usr/bin/env python3
"""Static checks of the skill wiring and the skill text rules: the IMP cases in
docs/qa/implement/build-a-plan.md and the QAS cases in docs/qa/qa-skills/write-cases.md that need
no agent run. Each check is named after its case ID and returns its problems.

    python3 scripts/check_skills.py              # check the repo, exit 1 on a problem
    python3 scripts/check_skills.py --self-test  # prove each check can fail, then check the repo
"""
import json
import os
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


def skill_lines(root: Path):
    for f in sorted((root / "skills").rglob("*.md")):
        lines = f.read_text().splitlines()
        for i, line in enumerate(lines):
            yield f.relative_to(root), i, lines


def imp_012(root: Path) -> list[str]:
    text = (root / "skills/implement/SKILL.md").read_text().split("## Steps", 1)[-1]
    i = text.find("git switch")
    if i < 0:
        return []
    step = re.split(r"(?m)^\d+\. ", text[:i])[-1]  # the numbered step up to the first switch
    return [] if re.search(r"\basks?\b", step) else [
        "skills/implement/SKILL.md runs `git switch` before it asks"]


def imp_013(root: Path) -> list[str]:
    return [f"{f}:{i + 1} runs `floatman:commit` without naming the ask or the yes"
            for f, i, lines in skill_lines(root)
            # the call may wrap after "run", so read it on this line and the next
            if re.search(r"(?i)\bruns?\s+`floatman:commit`", " ".join(lines[i:i + 2]))
            and not re.search(r"(?i)\bask|\byes\b", " ".join(lines[i:i + 3]))]


def imp_014(root: Path) -> list[str]:
    out = []
    for f, i, lines in skill_lines(root):
        m = re.search(r"git add (-A|--all|\.)(?![\w/])", lines[i])
        if m and not re.search(r"(?i)\bnever\b", lines[i][:m.start()]):
            out.append(f"{f}:{i + 1} stages everything: {m.group(0)}")
    return out


def qfl_001(root: Path) -> list[str]:
    """quick-flow: user-invoked, short, calls only implement and commit (TICKET014)."""
    f = "skills/quick-flow/SKILL.md"
    text = (root / f).read_text()
    out = [f"{f} is not user-invoked"] if not re.search(
        r"(?m)^disable-model-invocation: true$", text) else []
    if len(text.split()) >= 400:
        out.append(f"{f} has {len(text.split())} words (limit 400)")
    out += [f"{f} does not name `{n}`" for n in ("implement", "floatman:commit") if f"`{n}`" not in text]
    # a slash command it suggests (/floatman:flow) is fine; a skill it runs is not
    out += [f"{f} runs `{m}`" for m in sorted(set(re.findall(r"(?<!/)floatman:(?!commit\b)[\w-]+", text)))]
    if "**delegate-read**" in text:
        out.append(f"{f} starts subagents (**delegate-read**)")
    out += [f"{doc} does not list `quick-flow`" for doc in ("README.md", "CLAUDE.md")
            if "`quick-flow" not in (root / doc).read_text()]
    return out


def missing(text: str, rules: dict[str, str], where: str) -> list[str]:
    flat = re.sub(r"\s*\n\s*", " ", text)  # prose rules may wrap; the table rule needs the lines
    return [f"{where} does not say {name}" for name, rx in rules.items()
            if not (re.search(rx, text) or re.search(rx, flat))]


def flw_001(root: Path) -> list[str]:
    """Only flow reads the Flow: setting; no line means full (TICKET015)."""
    out = missing((root / "skills/flow/SKILL.md").read_text(), {
        "`Flow: lite`": r"`Flow: lite`",
        "that no line means full": r"(?i)no line[^.]*`full`",
        "where the short path is": r"\(reference/lite\.md\)"}, "skills/flow/SKILL.md")
    full = [*sorted((root / "skills").glob("loop-*")), root / "skills/fix", root / "skills/idea"]
    return out + [f"skills/{d.name}/SKILL.md reads `Flow: lite`" for d in full
                  if "Flow: lite" in (d / "SKILL.md").read_text()]


# skills that start subagents or write the documents lite leaves out
NOT_LITE = re.compile(r"\b(?:(?:loop|eng|qa|docs|design)-[a-z][\w-]*"
                      r"|pm-(?:grill|spec|implement|ticket-(?:recommend|research|plan|split)))\b")


def flw_002(root: Path) -> list[str]:
    """The short path: no subagent, no document, both gates, push asked (TICKET015)."""
    f = "skills/flow/reference/lite.md"
    text = (root / f).read_text()
    out = [f"{f} names `{m}`" for m in sorted(set(NOT_LITE.findall(text)))]
    if "**delegate-read**" in text:
        out.append(f"{f} starts subagents (**delegate-read**)")
    rules = {f"`{n}`": rf"`{n}`" for n in ("pm-ticket-creation", "pm-ticket-pick", "implement",
                                          "floatman:commit", "Approve", "Change", "Drop")}
    rules |= {"that it starts no subagent": r"(?i)start no subagent",
              "that the plan comes before any edit": r"(?i)edit no project file before the yes",
              "the test-first rule": r"(?i)test first",
              "that it stops before implement's commit": r"(?i)never its commit",
              "that a branch with work is never deleted": r"(?i)a branch with changes or commits, keeps",
              "that push is asked": r"(?i)\*\*Push\.\*\*[^.]*\bask\b"}
    return out + missing(text, rules, f)


def flw_009(root: Path) -> list[str]:
    """Init asks for full or lite and writes the line flow reads (TICKET016)."""
    d = "skills/pm-init-project"
    return (missing((root / d / "templates/AGENTS.md").read_text(),
                    {"`Flow: {{flow}}`": r"(?m)^Flow: \{\{flow\}\}$"}, f"{d}/templates/AGENTS.md")
            + missing((root / d / "SKILL.md").read_text(),
                      {"`Full`": r"`Full`", "`Lite`": r"`Lite`", "how `{{flow}}` is filled": r"`\{\{flow\}\}`"},
                      f"{d}/SKILL.md"))


def flw_010(root: Path) -> list[str]:
    """Upgrade reports a missing Flow: line, shows the setting and can switch it (TICKET016)."""
    f = "skills/pm-upgrade-project/SKILL.md"
    return missing((root / f).read_text(), {
        "that no `Flow:` line is missing": r"\*\*Flow:\*\*[^.]*no line[^.]*`missing`",
        "the current setting with `Full` / `Lite`": r"(?i)flow `<current>`[^.]*`Full` / `Lite`",
        "that a missing line is a fix on any pick": r"(?i)missing or `drift` line is a fix"}, f)


def flw_011(root: Path) -> list[str]:
    """The README explains full, lite and the switch, with no saving nobody measured (TICKET016)."""
    paras = [p for p in (root / "README.md").read_text().split("\n\n")
             if all(w in p for w in ("`Flow: full`", "`Flow: lite`", "`pm-upgrade-project`"))]
    if not paras:
        return ["README.md has no paragraph with `Flow: full`, `Flow: lite` and `pm-upgrade-project`"]
    return [f"README.md claims a saving: {m[0]}" for p in paras
            for m in re.finditer(r"(?i)\d[\d.,]*\s*(?:%|percent|k?\s*tokens|x\b|times\b)|\b(?:cheaper|saves?|(?:fewer|less) tokens)\b", p)]


# QDR003: the test pyramid and what priority decides
PYRAMID = {
    "the pyramid table": r"(?im)^\|\s*unit\b.*\n\|\s*integration\b.*\n\|\s*(e2e|end-to-end)\b",
    "P1 is always automated": r"(?i)P1[^.]*always automated",
    "P2 is unit or integration only": r"(?i)P2[^.]*unit or integration",
    "P3 is manual (P3)": r"manual \(P3\)",
    "a crucial flow gets at most one e2e": r"(?i)crucial flow[^.]*(at most one|one) e2e",
    "Needs:": r"`Needs:`",
}


def qas_001(root: Path) -> list[str]:
    return missing((root / "shared/qa/README.md").read_text(), PYRAMID, "shared/qa/README.md")


def qas_002(root: Path) -> list[str]:
    text = (root / "shared/qa/TEMPLATE-flow.md").read_text()
    return [] if re.search(r"(?m)^- \*\*Automated:\*\*.*\n- \*\*Needs:\*\* ", text) else [
        "shared/qa/TEMPLATE-flow.md has no `Needs:` line after `Automated:`"]


def qas_003(root: Path) -> list[str]:
    text = (root / "skills/qa-test-cases/SKILL.md").read_text()
    step = re.search(r"(?ms)^3\. \*\*Write cases\.\*\*.*?(?=^\d+\. )", text)
    rules = {k: PYRAMID[k] for k in ("P3 is manual (P3)", "Needs:")}
    rules |= {"priority first": r"(?i)priority first", "e2e only for a crucial flow":
              r"(?i)e2e only for a crucial flow", "P2 never e2e": r"(?i)P2[^.]*never e2e"}
    if not step:
        return ["skills/qa-test-cases/SKILL.md has no step 3 **Write cases.**"]
    return missing(step.group(0), rules, "skills/qa-test-cases/SKILL.md step 3")


def qas_006(root: Path) -> list[str]:
    text = (root / "skills/qa-test-build/SKILL.md").read_text()
    step = re.search(r"(?ms)^4\. \*\*Build\.\*\*.*?(?=^\d+\. )", text)
    if not step:
        return ["skills/qa-test-build/SKILL.md has no step 4 **Build.**"]
    rules = {"it compares the test with `Needs:`": r"(?i)more than[^.]*`Needs:`",
             "it stops and asks": r"(?i)stop[^.]*(\.[^.]*)?\bask",  # the ask may be the next sentence
             "the three choices": r"Move down a level[^.]*Keep and update `?Needs:?`?[^.]*Leave manual",
             "old cases build as before": r"(?i)no `Needs:` line[^.]*as before"}
    return missing(step.group(0), rules, "skills/qa-test-build/SKILL.md step 4")


def qas_007(root: Path) -> list[str]:
    text = (root / "skills/eng-review/reference/criteria.md").read_text()
    row = re.search(r"(?m)^\|\s*B\s*\|\s*`tests`.*$", text)
    if not row:
        return ["skills/eng-review/reference/criteria.md has no `tests` row"]
    rules = {"read the case's flow file": r"`docs/qa/` flow file of each case",
             "a test above its case's level": r"(?i)above its case's level",
             "a test that starts more than `Needs:`": r"(?i)starts more than its case's `Needs:`",
             "e2e only on a crucial flow": r"(?i)e2e only on a \*\*Crucial flow\*\*",
             "at most one e2e per flow": r"(?i)at most one per flow",
             "each new automated case has `Needs:`": r"(?i)new automated case has `Needs:`",
             "old cases may have no `Needs:`": r"(?i)written before the rule"}
    return missing(row.group(0), rules, "the eng-review `tests` row")


def ins_001(root: Path) -> list[str]:
    market = json.loads((root / ".agents/plugins/marketplace.json").read_text())
    entry = next((p for p in market.get("plugins", []) if p.get("name") == "floatman"), None)
    if not entry:
        return [".agents/plugins/marketplace.json has no floatman plugin"]
    plugin = root / entry["source"]["path"]
    manifest = json.loads((plugin / ".codex-plugin/plugin.json").read_text())
    out = [f".codex-plugin/plugin.json names {k} (skills and hooks only)"
           for k in ("agents", "mcpServers", "apps") if k in manifest]
    if os.path.normpath(str(manifest.get("hooks", "."))) == "hooks/hooks.json":
        out.append(".codex-plugin/plugin.json shares Claude Code's hooks/hooks.json")
    skills = plugin / manifest.get("skills", "")
    out += [f"Codex plugin skills path has no {d.name}"
            for d in sorted((root / "skills").iterdir())
            if (d / "SKILL.md").exists() and not (skills / d.name / "SKILL.md").exists()]
    return out


def ins_002(root: Path) -> list[str]:
    main = json.loads((root / "package.json").read_text()).get("main", "")
    if not main:
        return ["package.json has no main entry"]
    if not re.search(r"new URL\(\"\./skills\"", (root / main).read_text()):
        return [f"{main} does not add the package's skills/ folder"]
    return []


def ins_003(root: Path) -> list[str]:
    want = json.loads((root / ".claude-plugin/plugin.json").read_text())["version"]
    out = []
    for path in (".codex-plugin/plugin.json", "package.json"):
        have = json.loads((root / path).read_text()).get("version")
        if have != want:
            out.append(f"{path} has version {have}, .claude-plugin/plugin.json has {want}")
    return out


def ins_004(root: Path) -> list[str]:
    text = (root / "skills/upgrade-floatman-skills/SKILL.md").read_text()
    return missing(text, {k: re.escape(k) for k in ("Codex plugin", "OpenCode plugin",
                   "codex plugin marketplace upgrade", "opencode plugin update")},
                   "skills/upgrade-floatman-skills/SKILL.md")


def hook_005(root: Path) -> list[str]:
    """Codex names its own hooks file with PermissionRequest; Claude's file has none (ADR003)."""
    path = json.loads((root / ".codex-plugin/plugin.json").read_text()).get("hooks", "")
    if not isinstance(path, str) or not path or os.path.normpath(path) == "hooks/hooks.json":
        return [".codex-plugin/plugin.json names no hooks file of its own"]
    if not (root / path).is_file():
        return [f"{path} missing"]
    out = []
    if "PermissionRequest" not in json.loads((root / path).read_text()).get("hooks", {}):
        out.append(f"{path} registers no PermissionRequest")
    if "PermissionRequest" in json.loads((root / "hooks/hooks.json").read_text()).get("hooks", {}):
        out.append("hooks/hooks.json registers PermissionRequest (Claude Code would post twice)")
    return out


CHECKS = {
    "IMP-004 implement names no domain": imp_004,
    "IMP-005 each loop commits through its domain implement skill": imp_005,
    "IMP-007 harness has an implement fallback": imp_007,
    "IMP-008 README and CLAUDE.md list the implement skills": imp_008,
    "IMP-012 implement asks before it switches branch": imp_012,
    "IMP-013 every floatman:commit call states its ask": imp_013,
    "IMP-014 no skill stages everything": imp_014,
    "QFL-001 quick-flow is user-invoked, short and self-contained": qfl_001,
    "FLW-001 only flow reads the setting, and no line means full": flw_001,
    "FLW-002 the short path starts no subagent, writes no document and keeps both gates": flw_002,
    "FLW-009 init asks for full or lite and writes the line": flw_009,
    "FLW-010 upgrade reports a missing line and can switch the setting": flw_010,
    "FLW-011 the README explains full, lite and how to switch": flw_011,
    "QAS-001 the QA README states the test pyramid and priority rules": qas_001,
    "QAS-002 the flow template has a Needs line": qas_002,
    "QAS-003 qa-test-cases writes cases by priority, level and Needs": qas_003,
    "QAS-006 qa-test-build stops when a test needs more than its case's Needs": qas_006,
    "QAS-007 the tests reviewer flags tests that break the cost rules": qas_007,
    "INS-001 the Codex marketplace leads to every skill": ins_001,
    "INS-002 the OpenCode plugin adds the skills folder": ins_002,
    "INS-003 plugin versions match": ins_003,
    "INS-004 upgrade-floatman-skills updates Codex and OpenCode installs": ins_004,
    "HOOK-005 each agent registers its own hooks file": hook_005,
}


def run(root: Path) -> list[str]:
    out = []
    for name, check in CHECKS.items():
        try:
            out += [f"{name}: {p}" for p in check(root)]
        except OSError as e:
            out.append(f"{name}: {e.filename} missing")
    return out


GOOD_README = """| Unit | logic | none |
| Integration | services | low |
| E2E | crucial happy paths | full stack |

- P1: always automated. P2: unit or integration only. P3: `Automated: manual (P3)`.
- A crucial flow gets at most one e2e test. Each new automated case has `Needs:`.
"""
GOOD_STEP3 = """3. **Write cases.**
   - Priority first; P2 never e2e; P3 is `manual (P3)`; e2e only for a crucial flow's main path.
   - `Needs:` on each new automated case.
4. **Approve.**
"""

GOOD_BUILD = """4. **Build.**
   - The test needs more than the case's `Needs:`: stop on that case and ask per ask.md:
     `Move down a level`, `Keep and update Needs:`, `Leave manual`. No `Needs:` line: build as before.
5. **Gates.**
"""

GOOD_TESTS_ROW = ("| B | `tests` | `haiku` | Test cost, from the `docs/qa/` flow file of each case: "
                  "none above its case's level; none starts more than its case's `Needs:` says; "
                  "e2e only on a **Crucial flow**'s main path, at most one per flow; each new "
                  "automated case has "
                  "`Needs:` (one written before the rule may have none). |\n")


GOOD_MARKET = ('{"name": "floatman", "plugins": [{"name": "floatman", '
               '"source": {"source": "local", "path": "./"}}]}')
GOOD_CODEX = ('{"name": "floatman", "version": "1.0.0", "skills": "./skills/", '
              '"hooks": "./hooks/codex-hooks.json"}')
GOOD_CODEX_HOOKS = '{"hooks": {"PermissionRequest": [{"hooks": [{"type": "command"}]}]}}'
GOOD_CLAUDE_HOOKS = '{"hooks": {"Notification": [{"hooks": [{"type": "command"}]}]}}'
GOOD_UPGRADE = ("1. **Find the install.** Codex plugin: ... OpenCode plugin: ...\n"
                "2. Codex plugin: `codex plugin marketplace upgrade floatman`. "
                "OpenCode plugin: `opencode plugin update floatman`.\n")
GOOD_QUICK = ("---\nname: quick-flow\ndisable-model-invocation: true\n---\n"
              "Too big: suggest `/floatman:flow <request>`. Run `implement`, then `floatman:commit`.\n")
GOOD_FLOW = "`Flow: lite`: follow [lite.md](reference/lite.md). No line means `full`.\n"
GOOD_LITE = ("Start no subagent. `pm-ticket-pick` or `pm-ticket-creation`. Edit no project file before "
             "the yes. No: a branch with changes or commits, keeps it.\nRun `implement`, never its commit. Code: test first.\n"
             "Ask `Approve`, `Change`, `Drop`. Yes: run `floatman:commit`.\n**Push.** Show it and ask.\n")
GOOD_INIT = "Ask `Full` or `Lite`; fill `{{flow}}`.\n"
GOOD_FLOW_LINE = "Flow: {{flow}}\n"
GOOD_SWITCH = "- **Flow:** no line is `missing`.\n- Flow `<current>`: `Full` / `Lite`. A missing or `drift` line is a fix.\n"
GOOD_FLOW_DOC = "\n\n`Flow: full` or `Flow: lite`; switch with `pm-upgrade-project`.\n\n"


def self_test() -> None:
    """Each check passes on a minimal good tree and fails when its rule is broken."""
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        files = {
            "skills/implement/SKILL.md": "## Steps\n\n1. Show a plan and ask yes. On `main`, "
                                         "first `git switch -c x`.\n2. Run `floatman:commit` "
                                         "(it asks yes or no). Never `git add -A`.\n",
            "shared/harness.md": "| `implement` | Build, check, commit. |\n",
            "README.md": " ".join(f"`{n}`" for n in LISTED + ["quick-flow"]) + GOOD_FLOW_DOC,
            "CLAUDE.md": " ".join(f"`{n}`" for n in LISTED + ["quick-flow"]) + "\n",
            "skills/quick-flow/SKILL.md": GOOD_QUICK,
            "skills/flow/SKILL.md": GOOD_FLOW,
            "skills/flow/reference/lite.md": GOOD_LITE,
            "skills/pm-init-project/SKILL.md": GOOD_INIT,
            "skills/pm-init-project/templates/AGENTS.md": GOOD_FLOW_LINE,
            "skills/pm-upgrade-project/SKILL.md": GOOD_SWITCH,
            "skills/fix/SKILL.md": "fix\n",
            "skills/idea/SKILL.md": "idea\n",
            "shared/qa/README.md": GOOD_README,
            "shared/qa/TEMPLATE-flow.md": "- **Automated:** pending\n- **Needs:** none\n",
            "skills/qa-test-cases/SKILL.md": GOOD_STEP3,
            "skills/qa-test-build/SKILL.md": GOOD_BUILD,
            "skills/eng-review/reference/criteria.md": GOOD_TESTS_ROW,
            ".claude-plugin/plugin.json": '{"version": "1.0.0"}',
            ".agents/plugins/marketplace.json": GOOD_MARKET,
            ".codex-plugin/plugin.json": GOOD_CODEX,
            "hooks/codex-hooks.json": GOOD_CODEX_HOOKS,
            "hooks/hooks.json": GOOD_CLAUDE_HOOKS,
            "package.json": '{"version": "1.0.0", "main": "opencode.ts"}',
            "opencode.ts": 'const root = fileURLToPath(new URL("./skills", import.meta.url))\n',
            "skills/upgrade-floatman-skills/SKILL.md": GOOD_UPGRADE,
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
            imp_012: ("skills/implement/SKILL.md", "## Steps\n\n1. `git switch -c x`, then ask yes.\n"),
            imp_013: ("skills/implement/SKILL.md", "## Steps\n\n1. Stage the files and run\n"
                                                   "   `floatman:commit` yourself.\n"),
            imp_014: ("skills/implement/SKILL.md", "## Steps\n\n1. Stage everything (`git add -A`).\n"),
            qas_001: ("shared/qa/README.md", GOOD_README.replace("always automated", "automated")),
            qas_002: ("shared/qa/TEMPLATE-flow.md", "- **Automated:** pending\n"),
            qas_003: ("skills/qa-test-cases/SKILL.md", GOOD_STEP3.replace("manual (P3)", "manual")),
            qas_006: ("skills/qa-test-build/SKILL.md", GOOD_BUILD.replace("Leave manual", "Skip")),
            qas_007: ("skills/eng-review/reference/criteria.md",
                      GOOD_TESTS_ROW.replace("**Crucial flow**'s main path", "any flow")),
            ins_001: (".codex-plugin/plugin.json", GOOD_CODEX.replace("./skills/", "./skill/")),
            ins_002: ("opencode.ts", "export default {}\n"),
            ins_003: ("package.json", '{"version": "0.9.0", "main": "opencode.ts"}'),
            ins_004: ("skills/upgrade-floatman-skills/SKILL.md",
                      GOOD_UPGRADE.replace("opencode plugin update", "git pull")),
            hook_005: ("hooks/hooks.json", GOOD_CLAUDE_HOOKS.replace("Notification", "PermissionRequest")),
            qfl_001: ("skills/quick-flow/SKILL.md", GOOD_QUICK.replace(": true", ": false")),
            flw_001: ("skills/loop-qa/SKILL.md", "1. `qa-implement`, unless `Flow: lite`.\n"),
            flw_002: ("skills/flow/reference/lite.md", GOOD_LITE + "Use **delegate-read**.\n"),
        }
        for check, path, good, bads in (
                (flw_001, "skills/flow/SKILL.md", GOOD_FLOW,
                 [GOOD_FLOW.replace(w, "x") for w in ("`Flow: lite`", "No line", "reference/lite.md")]),
                (flw_002, "skills/flow/reference/lite.md", GOOD_LITE,
                 [GOOD_LITE + f"Run `{n}`.\n" for n in ("loop-pm", "eng-review", "pm-ticket-plan",
                                                        "pm-ticket-recommend")]
                 + [GOOD_LITE.replace(w, "x") for w in (
                     "Start no subagent", "before the yes", "never its commit", "test first",
                     "`pm-ticket-creation`", "`pm-ticket-pick`", "`implement`", "`floatman:commit`",
                     "`Approve`", "`Change`", "`Drop`", "keeps it", "and ask.")]),
                (flw_009, "skills/pm-init-project/SKILL.md", GOOD_INIT,
                 [GOOD_INIT.replace(w, "x") for w in ("`Full`", "`Lite`", "`{{flow}}`")]),
                (flw_009, "skills/pm-init-project/templates/AGENTS.md", GOOD_FLOW_LINE, ["Flow: lite\n"]),
                (flw_010, "skills/pm-upgrade-project/SKILL.md", GOOD_SWITCH,
                 [GOOD_SWITCH.replace(w, "x") for w in ("no line", "`<current>`", "`Lite`", "is a fix")]),
                (flw_011, "README.md", (root / "README.md").read_text(),
                 ["`Flow: lite` only\n"] + [GOOD_FLOW_DOC.replace("; switch", f", {n}; switch") for n in (
                     "40% cheaper", "20k tokens less", "3x less", "cheaper", "saves tokens", "fewer tokens")])):
            for bad in bads:
                (root / path).write_text(bad)
                assert check(root), f"{check.__name__} must fail on: {bad}"
            (root / path).write_text(good)
        for bad in (GOOD_QUICK + "word " * 400, GOOD_QUICK.replace("`implement`", "it"),
                    GOOD_QUICK + "Run `floatman:eng-review`.\n", GOOD_QUICK + "Use **delegate-read**.\n"):
            (root / "skills/quick-flow/SKILL.md").write_text(bad)
            assert qfl_001(root), f"qfl_001 must fail on: {bad[-40:].strip()}"
        (root / "skills/quick-flow/SKILL.md").write_text(GOOD_QUICK)
        (root / "README.md").write_text("`fix`\n")
        assert qfl_001(root) == ["README.md does not list `quick-flow`"], qfl_001(root)
        (root / "README.md").write_text(" ".join(f"`{n}`" for n in LISTED + ["quick-flow"]) + GOOD_FLOW_DOC)
        (root / ".codex-plugin/plugin.json").write_text(GOOD_CODEX[:-1] + ', "agents": "./agents/"}')
        assert ins_001(root), "ins_001 must fail when the Codex manifest names agents"
        (root / ".codex-plugin/plugin.json").write_text(GOOD_CODEX.replace("codex-hooks", "hooks"))
        assert ins_001(root), "ins_001 must fail when Codex shares Claude's hooks/hooks.json"
        assert hook_005(root), "hook_005 must fail when Codex shares Claude's hooks/hooks.json"
        (root / ".codex-plugin/plugin.json").write_text(GOOD_CODEX)
        (root / "hooks/codex-hooks.json").write_text(GOOD_CLAUDE_HOOKS)
        assert hook_005(root), "hook_005 must fail when the Codex hooks file has no PermissionRequest"
        (root / "hooks/codex-hooks.json").unlink()
        assert hook_005(root), "hook_005 must fail when the Codex hooks file is missing"
        (root / "hooks/codex-hooks.json").write_text(GOOD_CODEX_HOOKS)
        for word in ("Codex plugin", "OpenCode plugin", "codex plugin marketplace upgrade",
                     "opencode plugin update"):
            (root / "skills/upgrade-floatman-skills/SKILL.md").write_text(GOOD_UPGRADE.replace(word, "x"))
            assert ins_004(root), f"ins_004 must fail without: {word}"
        (root / "skills/upgrade-floatman-skills/SKILL.md").write_text(GOOD_UPGRADE)
        (root / "package.json").write_text('{"version": "1.0.0"}')
        assert ins_002(root) == ["package.json has no main entry"], ins_002(root)
        (root / "package.json").write_text('{"version": "1.0.0", "main": "opencode.ts"}')
        (root / ".codex-plugin/plugin.json").write_text(GOOD_CODEX)
        (root / ".codex-plugin/plugin.json").write_text('{"version": "2.0.0", "skills": "./skills/"}')
        assert ins_003(root) == [".codex-plugin/plugin.json has version 2.0.0, "
                                 ".claude-plugin/plugin.json has 1.0.0"], ins_003(root)
        (root / ".codex-plugin/plugin.json").write_text(GOOD_CODEX)
        for check, (path, body) in breaks.items():
            good = (root / path).read_text()
            (root / path).write_text(body)
            assert check(root), f"{check.__name__} must fail on: {body.strip()}"
            (root / path).write_text(good)
        for rule in ("Priority first", "e2e only for a crucial flow", "P2 never e2e"):
            (root / "skills/qa-test-cases/SKILL.md").write_text(GOOD_STEP3.replace(rule, "x"))
            assert qas_003(root), f"qas_003 must fail without: {rule}"
        (root / "skills/qa-test-cases/SKILL.md").write_text("3. **Build.**\n")
        assert qas_003(root) == ["skills/qa-test-cases/SKILL.md has no step 3 **Write cases.**"]
        (root / "skills/qa-test-cases/SKILL.md").write_text(GOOD_STEP3)
        (root / "skills/implement/SKILL.md").write_text("## Steps\n\n1. It asks yes; then `git switch -c x`.\n")
        assert imp_012(root) == [], imp_012(root)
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
