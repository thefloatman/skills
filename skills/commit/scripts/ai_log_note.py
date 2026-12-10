#!/usr/bin/env python3
"""Store a trimmed, PII-scrubbed Claude Code transcript as a git note on a commit.

Usage:
  ai_log_note.py [rev]                     note for the session in rev's AI-Tool-Logs trailer
  ai_log_note.py [rev] --carry <rev>...    also append the notes of these commits (squash)
  ai_log_note.py --self-test

Notes go to refs/notes/ai-logs, one JSONL line per message. Never fails a commit: problems are
printed as `warning:` lines and the exit code stays 0.
"""
import getpass
import json
import re
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True  # importing trailers must not leave __pycache__ in the plugin
sys.path.insert(0, str(Path(__file__).resolve().parent))
from trailers import find_transcript  # noqa: E402

NOTES_REF = "ai-logs"
HEAD_CHARS = 300

SECRETS = [
    re.compile(r"-----BEGIN [A-Z ]*KEY-----.*?-----END [A-Z ]*KEY-----", re.S),
    re.compile(r"sk-ant-[\w-]{20,}"),
    re.compile(r"sk-[\w-]{20,}"),
    re.compile(r"AIza[\w-]{30,}"),
    re.compile(r"gh[pousr]_\w{30,}"),
    re.compile(r"github_pat_\w{20,}"),
]
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")
# Any home folder, also one cut short ("/Users/jd..."), when it is not the current home.
HOME_PATH = re.compile(r"/(?:Users|home)/[\w.-]+")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout.strip()


def warn(msg: str) -> None:
    print(f"warning: {msg}", file=sys.stderr)


def local_context() -> dict:
    """Values that identify this user or machine, read from the environment."""
    roots = [
        line[len("worktree "):]
        for line in git("worktree", "list", "--porcelain").splitlines()
        if line.startswith("worktree ")
    ]
    host = socket.gethostname()
    account = claude_account()
    emails = [git("config", "user.email"), git("config", "--global", "user.email"),
              account.get("emailAddress", "")]
    names = [getpass.getuser(), git("config", "user.name"), git("config", "--global", "user.name"),
             account.get("displayName", ""), account.get("fullName", "")]
    return {
        "roots": roots,
        "home": str(Path.home()),
        "names": [*names, *email_names(emails)],
        "emails": emails,
        "hosts": [host, host.removesuffix(".local")],
    }


def claude_account() -> dict:
    """Claude Code login (email, names): often not the git identity."""
    try:
        data = json.loads((Path.home() / ".claude.json").read_text(encoding="utf-8"))
        return {k: v for k, v in (data.get("oauthAccount") or {}).items() if isinstance(v, str)}
    except (OSError, ValueError, AttributeError):
        return {}


def email_names(emails: list[str]) -> list[str]:
    """Local part of each email and its first word: "jane.doe+x@a.b" gives jane.doe+x, jane."""
    out = []
    for email in filter(None, emails):
        local = email.split("@")[0]
        out += [local, re.split(r"[.+_-]", local)[0]]
    return out


def scrub(text: str, ctx: dict) -> str:
    for pattern in SECRETS:
        text = pattern.sub("[REDACTED]", text)
    for root in sorted(filter(None, ctx["roots"]), key=len, reverse=True):
        text = text.replace(root + "/", "").replace(root, ".")
    home = ctx["home"]
    text = re.sub(re.escape(home.replace("/", "-")) + r"[\w.-]*", "<project>", text)
    text = text.replace(home, "~")
    text = HOME_PATH.sub("~", text)
    for email in filter(None, ctx["emails"]):
        text = re.sub(re.escape(email), "<user>", text, flags=re.I)
    for host in sorted(filter(None, ctx["hosts"]), key=len, reverse=True):
        text = text.replace(host, "<host>")
    for name in filter(lambda n: n and len(n) >= 3, ctx["names"]):
        text = re.sub(re.escape(name), "<user>", text, flags=re.I)
    text = EMAIL.sub("[EMAIL]", text)
    return IPV4.sub(lambda m: m[0] if m[0].startswith(("127.", "0.")) else "[IP]", text)


def scrub_value(value, ctx: dict):
    if isinstance(value, str):
        return scrub(value, ctx)
    if isinstance(value, list):
        return [scrub_value(v, ctx) for v in value]
    if isinstance(value, dict):
        return {k: scrub_value(v, ctx) for k, v in value.items()}
    return value


def trim_block(block, ctx: dict):
    if not isinstance(block, dict):
        return block
    kind = block.get("type")
    if kind in ("thinking", "redacted_thinking"):
        return None
    if kind == "tool_result":
        raw = block.get("content")
        # scrub before cutting: a cut can split a path or email so the scrub no longer sees it
        s = scrub(raw if isinstance(raw, str) else json.dumps(raw), ctx)
        return {"type": "tool_result", "id": block.get("tool_use_id"), "len": len(s),
                "head": s[:HEAD_CHARS]}
    if kind == "tool_use":
        return {"type": "tool_use", "name": block.get("name"), "input": block.get("input")}
    return block


def trim(lines, session: str, ctx: dict) -> list[dict]:
    out = []
    for line in lines:
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(rec, dict) or rec.get("type") not in ("user", "assistant"):
            continue
        content = (rec.get("message") or {}).get("content")
        if isinstance(content, list):
            content = [b for b in (trim_block(x, ctx) for x in content) if b is not None]
        out.append({"s": session, "t": rec["type"], "ts": rec.get("timestamp"), "c": content})
    return out


def build_note(lines, session: str, ctx: dict) -> str | None:
    """Return the note text, or None if identifying values survived the scrub."""
    text = "".join(json.dumps(scrub_value(r, ctx)) + "\n" for r in trim(lines, session, ctx))
    leaks = [ctx["home"], *ctx["emails"], *(n for n in ctx["names"][:1] if n and len(n) >= 3),
             *(n for n in email_names(ctx["emails"]) if len(n) >= 3)]
    if any(v and v.lower() in text.lower() for v in leaks):
        return None
    return text


def merge_notes(notes: list[str]) -> str:
    """Join notes in order; a session already present is not added again."""
    seen, out = set(), []
    for note in notes:
        lines = [ln for ln in note.splitlines() if ln.strip()]
        sessions = {json.loads(ln).get("s") for ln in lines}
        if sessions & seen:
            continue
        seen |= sessions
        out.extend(lines)
    return "".join(ln + "\n" for ln in out)


def read_note(rev: str) -> str:
    return git("notes", f"--ref={NOTES_REF}", "show", rev)


def write_note(rev: str, text: str) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False) as f:
        f.write(text)
    r = subprocess.run(["git", "notes", "--ref", NOTES_REF, "add", "-f", "-F", f.name, rev],
                       capture_output=True, text=True)
    Path(f.name).unlink()
    if r.returncode:
        warn(f"git notes failed: {r.stderr.strip()}")


def note_for(rev: str) -> None:
    value = git("log", "-1", "--format=%(trailers:key=AI-Tool-Logs,valueonly)", rev)
    session = next((v.strip() for v in value.splitlines() if v.strip()), "").removesuffix(".jsonl")
    if not session:
        warn(f"no AI-Tool-Logs trailer on {rev} (harness without a transcript reader), no note")
        return
    path = find_transcript(session)
    if not path:
        warn(f"transcript {session}.jsonl not found, no note for {rev}")
        return
    with path.open(encoding="utf-8") as f:
        text = build_note(f, session, local_context())
    if text is None:
        warn(f"personal data survived the scrub, no note for {rev}")
        return
    write_note(rev, text)


def main(argv: list[str]) -> None:
    # split: zsh passes an unquoted $(git rev-list ...) as one newline-joined argument
    carry = " ".join(argv[argv.index("--carry") + 1:]).split() if "--carry" in argv else []
    args = argv[:argv.index("--carry")] if "--carry" in argv else argv
    rev = git("rev-parse", args[0] if args else "HEAD")
    if not rev:
        warn(f"unknown revision {args[0]}")
        return
    if not carry:
        note_for(rev)
        return
    merged = merge_notes([read_note(rev), *(read_note(c) for c in carry)])
    if merged:
        write_note(rev, merged)


def self_test() -> None:
    ctx = {"roots": ["/home/jdoe/src/proj", "/home/jdoe/src/proj-wt"], "home": "/home/jdoe",
           "names": ["jdoe", "Jane Doe"], "emails": ["jane@corp.example"],
           "hosts": ["janes-mac.local", "janes-mac"]}
    s = scrub(
        "cd /home/jdoe/src/proj/codebase && ls /home/jdoe/src/proj-wt/x /home/jdoe/.ssh "
        "~/.claude/projects/-home-jdoe-src-proj/a.jsonl by Jane Doe <jane@corp.example> "
        "on janes-mac.local, JDOE, bob@other.example 10.0.0.7 127.0.0.1 "
        "sk-ant-abcdefghijklmnopqrstuvwxyz AIza" + "x" * 35 + " ghp_" + "y" * 36, ctx)
    assert s == ("cd codebase && ls x ~/.ssh ~/.claude/projects/<project>/a.jsonl by <user> <<user>> "
                 "on <host>, <user>, [EMAIL] [IP] 127.0.0.1 [REDACTED] [REDACTED] [REDACTED]"), s
    key = "RSA " + "PRIVATE KEY"  # split so secret scanners do not flag this fixture
    assert scrub(f"a -----BEGIN {key}-----\nzz\n-----END {key}----- b", ctx) \
        == "a [REDACTED] b"

    lines = [
        json.dumps({"type": "user", "cwd": "/home/jdoe/src/proj", "timestamp": "t1",
                    "message": {"content": "hi from /home/jdoe/src/proj/a.py"}}),
        json.dumps({"type": "assistant", "timestamp": "t2", "message": {"content": [
            {"type": "thinking", "thinking": "secret thoughts"},
            {"type": "text", "text": "ok"},
            {"type": "tool_use", "id": "u1", "name": "Bash", "input": {"command": "ls"}}]}}),
        json.dumps({"type": "user", "timestamp": "t3", "message": {"content": [
            {"type": "tool_result", "tool_use_id": "u1", "content": "z" * 1000}]}}),
        json.dumps({"type": "system", "message": {"content": "dropped"}}),
        "not json",
    ]
    recs = [json.loads(x) for x in build_note(lines, "S1", ctx).splitlines()]
    # the cut must not split the home path: scrubbed first, so no "/home/jd" survives
    cut = [json.dumps({"type": "user", "message": {"content": [
        {"type": "tool_result", "tool_use_id": "u2", "content": "x" * 290 + " /home/jdoe/.ssh"}]}})]
    head = json.loads(build_note(cut, "S1", ctx))["c"][0]["head"]
    assert "/home/jd" not in head and head.endswith(" ~/.ssh"), head

    # a home folder cut short, or someone else's, becomes ~
    assert scrub("see /home/jd… and /Users/bob/x", ctx) == "see ~… and ~/x"

    # email local part and its first word count as the user's name
    ectx = {**ctx, "emails": ["jdoe.lists@mail.example"], "names": ["", ""]}
    ectx["names"] += email_names(ectx["emails"])
    assert scrub("grep -E 'jdoe|JDOE.LISTS|@mail'", ectx) == "grep -E '<user>|<user>|@mail'"

    assert [r["t"] for r in recs] == ["user", "assistant", "user"], recs
    assert recs[0] == {"s": "S1", "t": "user", "ts": "t1", "c": "hi from a.py"}, recs[0]
    assert [b["type"] for b in recs[1]["c"]] == ["text", "tool_use"], recs[1]
    assert recs[2]["c"][0] == {"type": "tool_result", "id": "u1", "len": 1000, "head": "z" * 300}

    # guard: home in another case survives the scrub when the login is unknown, so no note
    odd = [json.dumps({"type": "user", "message": {"content": "/HOME/JDOE"}})]
    assert build_note(odd, "S1", {**ctx, "names": [""]}) is None

    a = '{"s": "A", "t": "user"}\n'
    b = '{"s": "B", "t": "user"}\n{"s": "B", "t": "assistant"}\n'
    assert merge_notes([a, b, a, ""]) == a + b
    print("self-test ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        try:
            main(sys.argv[1:])
        except Exception as e:  # never fail the commit
            warn(f"ai_log_note: {e}")
