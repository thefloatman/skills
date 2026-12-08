#!/usr/bin/env python3
"""Print git `--trailer` args with AI audit metadata read from the live agent session.

One reader per harness (READERS); the first whose detect() matches the env supplies the values.
Every value comes from env vars or the session transcript; missing sources are omitted
(with a warning on stderr), never guessed. No reader matches: `AI-Harness: unknown` only.
"""
import json
import os
import shlex
import sys
import tempfile
from pathlib import Path


def find_transcript(session_id: str) -> Path | None:
    hits = list((Path.home() / ".claude" / "projects").glob(f"*/{session_id}.jsonl"))
    return hits[0] if hits else None


def parse_transcript(path: Path) -> tuple[str | None, list[str]]:
    """Return (last real model id, sorted unique tool_use names)."""
    model, tools = None, set()
    with path.open(encoding="utf-8") as f:
        for line in f:
            try:
                msg = json.loads(line).get("message")
            except (json.JSONDecodeError, AttributeError):
                continue
            if not isinstance(msg, dict):
                continue
            m = msg.get("model")
            if m and not m.startswith("<"):  # skip "<synthetic>" entries
                model = m
            content = msg.get("content")
            if isinstance(content, list):
                tools.update(
                    b["name"]
                    for b in content
                    if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name")
                )
    return model, sorted(tools)


def read_claude_code(env: dict) -> dict:
    session_id = env.get("CLAUDE_CODE_SESSION_ID")
    transcript = find_transcript(session_id) if session_id else None
    model, tools = parse_transcript(transcript) if transcript else (None, [])
    return {
        "model": model,
        "coauthor": f"Claude ({model}) <noreply@anthropic.com>" if model else None,
        "session_id": session_id,
        "effort": env.get("CLAUDE_EFFORT"),
        "tools": tools,
        "transcript": transcript.name if transcript else None,  # file name only, no local path
    }


# (name, detect(env), read(env)). Add a harness here; keep the dict keys of read_claude_code.
READERS = [
    ("claude-code", lambda env: "CLAUDE_CODE_SESSION_ID" in env or "CLAUDECODE" in env, read_claude_code),
]


def build_trailers(env: dict) -> list[tuple[str, str]]:
    name, info = "unknown", {}
    for reader_name, detect, read in READERS:
        if detect(env):
            name, info = reader_name, read(env)
            break

    trailers: list[tuple[str, str]] = []
    if info.get("coauthor"):
        trailers.append(("Co-authored-by", info["coauthor"]))
    trailers.append(("AI-Harness", name))
    if info.get("model"):
        trailers.append(("AI-Model", info["model"]))
    if info.get("session_id"):
        trailers.append(("AI-Execution-ID", info["session_id"]))
    if info.get("effort"):
        trailers.append(("AI-Effort", info["effort"]))
    if info.get("tools"):
        trailers.append(("AI-Tools-Invoked", ", ".join(info["tools"])))
    if info.get("transcript"):
        trailers.append(("AI-Tool-Logs", info["transcript"]))

    if name == "unknown":
        print("warning: no session reader for this harness, only AI-Harness is set", file=sys.stderr)
    missing = {"AI-Model", "AI-Execution-ID", "AI-Effort", "AI-Tools-Invoked", "AI-Tool-Logs"}
    for key in sorted(missing - {k for k, _ in trailers}):
        print(f"warning: no source for {key}, omitted", file=sys.stderr)
    return trailers


def self_test() -> None:
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "s.jsonl"
        lines = [
            {"type": "assistant", "message": {"model": "claude-x", "content": [
                {"type": "tool_use", "name": "Bash"}, {"type": "text", "text": "hi"}]}},
            {"type": "assistant", "message": {"model": "<synthetic>", "content": []}},
            {"type": "user", "message": {"content": "plain string"}},
            {"type": "assistant", "message": {"model": "claude-y", "content": [
                {"type": "tool_use", "name": "Read"}, {"type": "tool_use", "name": "Bash"}]}},
        ]
        p.write_text("\n".join(json.dumps(x) for x in lines) + "\nnot json\n")
        assert parse_transcript(p) == ("claude-y", ["Bash", "Read"]), parse_transcript(p)
    assert build_trailers({}) == [("AI-Harness", "unknown")]
    assert build_trailers({"CLAUDE_EFFORT": "high", "CLAUDECODE": "1"}) == [
        ("AI-Harness", "claude-code"), ("AI-Effort", "high")]
    print("self-test ok")


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        self_test()
    else:
        for k, v in build_trailers(dict(os.environ)):
            print(f"--trailer {shlex.quote(f'{k}: {v}')}")
