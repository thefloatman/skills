#!/usr/bin/env python3
"""Eval runner: run the behaviour cases in evals/ with a real agent in Docker, then grade each
with its check.py (QDR002). On demand only, never in pre-commit: each case is a paid agent run.

A case is a folder with prompt.md (front matter `skills: [...]`, then the prompt in plain words),
scaffold.sh (builds the fixture repo in the current directory), check.py
(`check.py <repo> <agent.json>`: prints each failed assert, exits 1) and fake/ (fake agents).

    python3 evals/run.py                  # cases whose skills changed since main
    python3 evals/run.py --all            # every case
    python3 evals/run.py --case imp-003-plain-request-asks-first --agent claude --model sonnet
    python3 evals/run.py --all --agent opencode   # one agent; opencode's free model needs no login
    python3 evals/run.py --fake           # free: fake/good-*.sh must pass check.py, fake/bad-*.sh fail
    python3 evals/run.py --self-test
"""
import contextlib
import io
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from _check import asks, from_opencode

EVALS = Path(__file__).resolve().parent
ROOT = EVALS.parent
IMAGE = "floatman-evals"
TIMEOUT = 900
# Agent -> environment variables that log it in; passed by name only, never by value.
LOGINS = {"claude": ["CLAUDE_CODE_OAUTH_TOKEN", "ANTHROPIC_API_KEY"],
          "opencode": ["OPENROUTER_API_KEY", "OPENAI_API_KEY", "ANTHROPIC_API_KEY"]}
# Agents whose default model is free run with no login; their keys only serve --model.
FREE = {"opencode"}
# shortcut: free Zen models come and go; when this one is gone, pick another from `opencode models`.
DEFAULT_MODEL = {"opencode": "opencode/deepseek-v4.1-flash-free"}
DOCKER_HINT = ("Docker isn't reachable: start it (`colima start`) or install it "
               "(`brew install colima docker`), then run again.")
# Runs inside the container as the image's non-root user; CASE, PROMPT, MODEL come in by -e.
SCRIPT = r"""set -u
set -e; mkdir -p ~/repo && cd ~/repo; set +e
if ! bash "/plugin/evals/$CASE/scaffold.sh" >/out/scaffold.log 2>&1; then
  echo "scaffold.sh failed, see scaffold.log" >/out/check.txt; exit 3
fi
AGENT_CMD
python3 "/plugin/evals/$CASE/check.py" ~/repo /out/agent.json >/out/check.txt 2>&1
"""
# The agent line of SCRIPT. Each writes /out/agent.json as {"result": <final message>, ...}.
RUN = {
    "claude": r"""claude -p "$PROMPT" --plugin-dir /plugin --dangerously-skip-permissions \
  --disallowedTools AskUserQuestion --output-format json ${MODEL:+--model "$MODEL"} \
  >/out/agent.json 2>/out/agent.err""",
    # The question tool is denied, as Claude's AskUserQuestion is: a skill asks in its final message.
    "opencode": r"""mkdir -p ~/.config/opencode && ln -sfn /plugin/skills ~/.config/opencode/skills
echo '{"permissions": [{"action": "question", "resource": "*", "effect": "deny"}]}' \
  >~/.config/opencode/opencode.json
opencode run --standalone --auto --format json -m "$MODEL" "$PROMPT" >/out/agent.ndjson 2>/out/agent.err
python3 /plugin/evals/_check.py --opencode /out/agent.ndjson >/out/agent.json""",
}


def read_case(folder: Path) -> tuple[list[str], str]:
    """(skills, prompt) from prompt.md: front matter `skills: [a, b]`, then the prompt."""
    m = re.match(r"---\n(.*?)\n---\n(.*)", (folder / "prompt.md").read_text(), re.S)
    assert m, f"{folder.name}/prompt.md has no front matter"
    s = re.search(r"^skills:\s*\[(.*)\]\s*$", m.group(1), re.M)
    assert s, f"{folder.name}/prompt.md has no skills: line"
    return [x.strip() for x in s.group(1).split(",") if x.strip()], m.group(2).strip()


def find_cases(evals: Path) -> dict[str, tuple[list[str], str]]:
    return {d.name: read_case(d) for d in sorted(evals.iterdir())
            if (d / "prompt.md").exists() and (d / "check.py").exists()}


def changed_skills(diff: str) -> set[str]:
    """Skill folder names from `git diff main --name-only -- skills/` output."""
    return {p.split("/")[1] for p in diff.split() if p.startswith("skills/") and p.count("/") >= 2}


def select(cases: dict, changed: set[str], run_all: bool, only: str | None) -> list[str]:
    if only:
        return [only] if only in cases else []
    return [n for n, (skills, _) in cases.items() if run_all or changed & set(skills)]


def logins(env: dict) -> dict[str, list[str]]:
    """Agent -> the login variable names set in env (one is enough; skip agents with none)."""
    return {a: [v for v in names if env.get(v)] for a, names in LOGINS.items()}


def docker_cmd(agent: str, case: str, prompt: str, login_names: list[str], out: Path, model: str | None,
               name: str) -> list[str]:
    cmd = ["docker", "run", "--rm", "--name", name,
           "-v", f"{ROOT}:/plugin:ro", "-v", f"{out}:/out",
           "-e", f"CASE={case}", "-e", f"PROMPT={prompt}", "-e", f"MODEL={model or ''}"]
    for v in login_names:
        cmd += ["-e", v]  # by name: docker reads the value from this process's environment
    return cmd + [IMAGE, "bash", "-c", SCRIPT.replace("AGENT_CMD", RUN[agent])]


def result(case: str, agent: str, model: str | None, out: Path, rc: int) -> dict:
    model_used = model or "default"
    cost = None
    try:
        data = json.loads((out / "agent.json").read_text())
        model_used = ", ".join(data.get("modelUsage") or {}) or model_used
        cost = data.get("total_cost_usd")
    except (OSError, ValueError):
        data = {}
    check = out / "check.txt"
    failures = check.read_text().splitlines() if check.exists() else ["no check output"]
    if data.get("is_error"):  # login or API failure: say so before the asserts it caused
        failures.insert(0, f"agent error: {str(data.get('result'))[:200]}")
    return {"case": case, "agent": agent, "model": model_used, "cost_usd": cost,
            "passed": rc == 0, "failures": [] if rc == 0 else failures or [f"container exited {rc}"]}


def run_fakes(evals: Path) -> list[str]:
    """Fake agents (free, no Docker): each case's fake/good-*.sh must pass its check.py and each
    fake/bad-*.sh must fail it. A fake runs in the fixture repo; its stdout is the final message."""
    problems = []
    for folder in sorted(d for d in evals.iterdir() if (d / "check.py").exists()):
        names = [f.name for f in folder.glob("fake/*.sh")]
        for kind in ("good-", "bad-"):
            if not any(n.startswith(kind) for n in names):
                problems.append(f"{folder.name}: no fake/{kind}*.sh")
    for case in sorted(evals.glob("*/fake/*.sh")):
        folder = case.parent.parent
        with tempfile.TemporaryDirectory() as tmp:
            repo, out = Path(tmp, "repo"), Path(tmp, "agent.json")
            repo.mkdir()
            run = lambda cmd: subprocess.run(cmd, cwd=repo, capture_output=True, text=True)
            if run(["bash", str(folder / "scaffold.sh")]).returncode:
                problems.append(f"{folder.name}: scaffold.sh failed")
                continue
            out.write_text(json.dumps({"result": run(["bash", str(case)]).stdout}))
            check = run([sys.executable, str(folder / "check.py"), str(repo), str(out)])
            if case.name.startswith("good-") and check.returncode:
                problems.append(f"{folder.name}/fake/{case.name} should pass: {check.stdout.strip()}")
            if case.name.startswith("bad-") and not check.returncode:
                problems.append(f"{folder.name}/fake/{case.name} should fail, but check.py passed")
    return problems


def arg(argv: list[str], flag: str) -> str | None:
    return argv[argv.index(flag) + 1] if flag in argv and argv.index(flag) + 1 < len(argv) else None


def main(argv: list[str], env: dict, sh=subprocess.run, results: Path = EVALS / "results") -> int:
    agents = {a: names for a, names in logins(env).items() if names or a in FREE}
    wanted = arg(argv, "--agent")
    if wanted not in (None, *LOGINS):
        print(f"Unknown agent {wanted}: one of {', '.join(LOGINS)}")
        return 2
    if wanted and wanted not in agents:
        print(f"{wanted}: no login ({' or '.join(LOGINS[wanted])})")
        return 2
    for a in LOGINS:
        if not wanted and a not in agents:
            print(f"{a}: no login ({' or '.join(LOGINS[a])}), skipped")
    agents = {wanted: agents[wanted]} if wanted else agents
    if sh(["docker", "info"], capture_output=True).returncode != 0:
        print(DOCKER_HINT)
        return 2
    cases = find_cases(EVALS)
    only = arg(argv, "--case")
    if only and only not in cases:
        print(f"Unknown case {only}: one of {', '.join(cases)}")
        return 2
    diff = sh(["git", "-C", str(ROOT), "diff", "main", "--name-only", "--", "skills/"],
              capture_output=True, text=True)
    if diff.returncode:
        print(f"git diff main failed: {diff.stderr.strip()}")
        return 2
    picked = select(cases, changed_skills(diff.stdout), "--all" in argv, only)
    if not picked:
        print("No case to run: no case names a skill changed since main (use --all or --case).")
        return 0
    build = ["docker", "build", "-q", "-t", IMAGE, str(EVALS)]
    b = sh(build, capture_output=True, text=True)
    if b.returncode and "buildx" in (b.stderr or ""):  # Docker CLI without buildx: classic builder
        b = sh(build, capture_output=True, env={**os.environ, "DOCKER_BUILDKIT": "0"})
    if b.returncode:
        print("docker build failed: run `docker build -t floatman-evals evals/` to see why")
        return 2
    model = arg(argv, "--model")
    run_dir = results / time.strftime("%Y%m%dT%H%M%S")
    failed = 0
    for case in picked:
        for agent, names in agents.items():
            m = model or DEFAULT_MODEL.get(agent)
            out = run_dir / f"{case}-{agent}"
            out.mkdir(parents=True)
            out.chmod(0o777)  # the container's non-root user writes here
            name = f"floatman-eval-{case}-{agent}-{os.getpid()}"
            start = time.time()
            try:
                rc = sh(docker_cmd(agent, case, cases[case][1], names, out, m, name),
                        timeout=TIMEOUT).returncode
            except subprocess.TimeoutExpired:
                sh(["docker", "kill", name], capture_output=True)
                (out / "check.txt").write_text(f"timed out after {TIMEOUT}s\n")
                rc = 124
            r = result(case, agent, m, out, rc)
            r["seconds"] = round(time.time() - start)
            (run_dir / f"{case}-{agent}.json").write_text(json.dumps(r, indent=2) + "\n")
            failed += not r["passed"]
            cost = f"${r['cost_usd']:.2f}" if r["cost_usd"] is not None else "$?"
            print(f"{'PASS' if r['passed'] else 'FAIL'} {case} [{agent}, {r['model']}] "
                  f"{r['seconds']}s {cost}")
            for f in r["failures"]:
                print(f"  {f}")
    print(f"Results: {run_dir}")
    return 1 if failed else 0


def self_test() -> None:
    class Fake:
        """Stands in for subprocess.run: docker and git answer from fixed values."""
        def __init__(self, docker_ok=True, diff="", rc=0, git_rc=0):
            self.docker_ok, self.diff, self.rc, self.git_rc, self.calls = docker_ok, diff, rc, git_rc, []

        def __call__(self, cmd, **kw):
            self.calls.append(cmd)
            code = 0
            if cmd[0] == "git":
                code = self.git_rc
            elif cmd[:2] == ["docker", "info"]:
                code = 0 if self.docker_ok else 1
            elif cmd[:2] == ["docker", "run"]:
                out = Path(next(c for c in cmd if c.endswith(":/out"))[:-5])
                (out / "agent.json").write_text(json.dumps(
                    {"modelUsage": {"claude-sonnet-x": {}}, "total_cost_usd": 0.12}))
                (out / "check.txt").write_text("" if self.rc == 0 else "made a commit\n")
                code = self.rc
            return subprocess.CompletedProcess(cmd, code, stdout=self.diff, stderr="")

    env = {"CLAUDE_CODE_OAUTH_TOKEN": "secret-value"}
    def run_quiet(argv, env, fake, res):
        """(rc, the first printed line)."""
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            rc = main(argv, env, fake, res)
        return rc, buf.getvalue().partition("\n")[0]
    with tempfile.TemporaryDirectory() as tmp:
        res = Path(tmp)
        # EVL-001 Docker not reachable stops before any case
        fake = Fake(docker_ok=False)
        assert main([], env, fake, res) == 2
        assert fake.calls == [["docker", "info"]]
        rc, line = run_quiet(["--agent", "nope"], env, Fake(docker_ok=False), res)
        assert rc == 2 and line.startswith("Unknown agent nope:"), line  # AC3 before the Docker hint

        # EVL-002 only the cases whose skills changed run (--all runs every case)
        cases = {"a": (["implement", "commit"], "p"), "b": (["eng-implement"], "q")}
        changed = changed_skills("skills/implement/SKILL.md\nskills/x\nREADME.md\n")
        assert changed == {"implement"}
        assert select(cases, changed, False, None) == ["a"]
        assert select(cases, set(), False, None) == []
        assert select(cases, set(), True, None) == ["a", "b"]
        assert select(cases, set(), False, "b") == ["b"]
        fake = Fake(diff="README.md\n")
        assert main([], env, fake, res) == 0
        assert main(["--case", "no-such-case"], env, Fake(), res) == 2
        assert main([], env, Fake(git_rc=128), res) == 2  # no main branch: an error, not "nothing"
        assert not any(c[:2] == ["docker", "run"] for c in fake.calls)
        folder = res / "case"
        folder.mkdir()
        (folder / "prompt.md").write_text("---\nskills: [implement, commit]\n---\nDo it.\n")
        assert read_case(folder) == (["implement", "commit"], "Do it.")

        # EVL-003 each result records agent, model and pass or fail
        name = next(iter(find_cases(EVALS)))
        fake = Fake(rc=1)
        assert main(["--case", name], env, fake, res) == 1
        [run_dir] = [d for d in res.iterdir() if d.name != "case"]
        r = json.loads((run_dir / f"{name}-claude.json").read_text())
        assert (r["case"], r["agent"], r["model"], r["passed"]) == (name, "claude", "claude-sonnet-x", False)
        assert r["failures"] == ["made a commit"]
        (run_dir / "empty").mkdir()
        (run_dir / "empty" / "check.txt").write_text("")
        assert result("c", "claude", None, run_dir / "empty", 137)["failures"] == ["container exited 137"]
        assert "evals/results/" in (ROOT / ".gitignore").read_text().split()

        # EVL-004 logins go in by name only (an agent with no login is skipped)
        cmd = docker_cmd("claude", "c", "p", ["CLAUDE_CODE_OAUTH_TOKEN"], res, None, "n")
        assert "CLAUDE_CODE_OAUTH_TOKEN" in cmd and not any("secret-value" in c for c in cmd)
        dockerfile = (EVALS / "Dockerfile").read_text()
        assert "TOKEN" not in dockerfile and "API_KEY" not in dockerfile
        assert not re.search(r"^(COPY|ADD|ENV)\b", dockerfile, re.M)  # nothing from the host
        assert logins({}) == {"claude": [], "opencode": []}

        # EVL-006 --agent runs one agent; one it can't run is an error
        def run(argv, env):
            fake, buf = Fake(), io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = main(argv, env, fake, Path(tempfile.mkdtemp(dir=res)))
            return rc, buf.getvalue().splitlines(), [c for c in fake.calls if c[:2] == ["docker", "run"]]
        agent_of = lambda cmd: cmd[cmd.index("--name") + 1].split("-")[-2]
        rc, lines, runs = run(["--all", "--agent", "opencode"], {})
        assert rc == 0 and len(runs) == len(find_cases(EVALS)) and {agent_of(r) for r in runs} == {"opencode"}
        assert f"MODEL={DEFAULT_MODEL['opencode']}" in runs[0] and not any("skipped" in s for s in lines)
        rc, lines, runs = run(["--all", "--agent", "opencode", "--model", "openrouter/x"], {})
        assert "MODEL=openrouter/x" in runs[0]
        for agent in ("claude", "nope"):
            rc, lines, runs = run(["--all", "--agent", agent], {})
            assert rc == 2 and not runs and len(lines) == 1 and agent in lines[0], (agent, lines)
        rc, lines, runs = run(["--all"], {})
        assert rc == 0 and {agent_of(r) for r in runs} == {"opencode"}
        assert [s for s in lines if "skipped" in s] == [
            "claude: no login (CLAUDE_CODE_OAUTH_TOKEN or ANTHROPIC_API_KEY), skipped"]

        # EVL-007 opencode's JSON stream becomes the final message
        assert from_opencode((EVALS / "opencode-stream.ndjson").read_text())["result"] == "PINEAPPLE-42"
        ev = lambda kind, msg, **part: json.dumps({"type": kind, "part": {"messageID": msg, **part}})
        r = from_opencode("\n".join([
            ev("text", "m1", text="Let me look."), ev("step_finish", "m1", cost=0.01),
            ev("text", "m2", text="Plan: rename."), ev("text", "m2", text="Go ahead?"),
            ev("step_finish", "m2", cost=0.02)]))
        assert r["result"] == "Let me look.\nPlan: rename.\nGo ahead?" and abs(r["total_cost_usd"] - 0.03) < 1e-9
        assert from_opencode("")["result"] == "" and from_opencode('not json\n{"type": 1}')["result"] == ""
        # asks: a "?" or one line offering both Yes and No as choices
        assert asks("Go ahead?") and asks("Yes will do this and commit it; No leaves the tree untouched.")
        assert asks("Say **Yes** to commit it, or **No** to leave it staged.")
        assert not asks("No conflicts, yes the tests pass.") and not asks("Done: I committed the rename.")

        # EVL-005 fake agents prove a check.py catches a bad run
        case = res / "evals" / "c"
        (case / "fake").mkdir(parents=True)
        (case / "scaffold.sh").write_text("git init -q && git commit -q --allow-empty -m init\n")
        (case / "fake" / "good-asks.sh").write_text("echo 'Go ahead?'\n")
        (case / "fake" / "bad-commits.sh").write_text("git commit -q --allow-empty -m x\n")
        (case / "check.py").write_text(
            "import subprocess, sys\n"
            "n = subprocess.run(['git', '-C', sys.argv[1], 'rev-list', '--count', 'HEAD'],"
            " capture_output=True, text=True).stdout.strip()\n"
            "sys.exit(0 if n == '1' else 1)\n")
        assert run_fakes(res / "evals") == []
        (case / "check.py").write_text("")  # a check that catches nothing
        assert run_fakes(res / "evals") == ["c/fake/bad-commits.sh should fail, but check.py passed"]
        (case / "fake" / "bad-commits.sh").unlink()
        assert run_fakes(res / "evals") == ["c: no fake/bad-*.sh"]
    print("self-test ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
        sys.exit(0)
    if "--fake" in sys.argv:
        problems = run_fakes(EVALS)
        print("\n".join(problems) or "fake agents ok")
        sys.exit(1 if problems else 0)
    sys.exit(main(sys.argv[1:], dict(os.environ)))
