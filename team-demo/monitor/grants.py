#!/usr/bin/env python3
"""Cấp thêm MCP và WebSearch/WebFetch cho thành viên theo custom/overrides.json ("on").

  grants.py apply   ghi dòng `tools:` của từng agent = bản gốc + phần được cấp thêm (chạy trong bước sync)
  grants.py check   file agent mặc định có bị sửa ngoài dòng `tools:` không

Bản gốc của dòng `tools:` và dấu vân tay phần còn lại nằm trong .claude/defaults.agents.json.
Chỉ cấp được MCP và WebSearch/WebFetch; công cụ file (Read, Write...) thuộc về vai trò, không đổi ở đây.
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".claude" / "agents"
BASE = ROOT / ".claude" / "defaults.agents.json"
OVERRIDES = ROOT / "custom" / "overrides.json"
NAME = re.compile(r"^[a-z][a-z0-9-]{1,30}$")


def split(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    at = next((i for i, x in enumerate(lines) if x.startswith("tools:")), None)
    return lines, at


def rest_sum(lines, at):
    return hashlib.sha256("\n".join(lines[:at] + lines[at + 1:]).encode()).hexdigest()


def granted(role):
    try:
        on = json.loads(OVERRIDES.read_text(encoding="utf-8")).get("on", {}).get(role, [])
    except (OSError, ValueError):
        return []
    out = []
    for item in on:
        kind, _, name = str(item).partition(":")
        if kind == "mcp" and NAME.match(name):
            out.append(f"mcp__{name}__*")
        elif kind == "tool" and name in ("WebSearch", "WebFetch"):
            out.append(name)
    return out


def apply():
    base = json.loads(BASE.read_text(encoding="utf-8")) if BASE.exists() else {}
    for path in sorted(AGENTS.glob("*.md")):
        role = path.stem
        lines, at = split(path)
        if at is None:
            continue
        if role in base:
            tools = [t.strip() for t in base[role]["tools"].split(",")]
        else:  # role của project: file vừa được chép mới từ custom/agents
            tools = [t.strip() for t in lines[at][6:].split(",")]
        tools += [t for t in granted(role) if t not in tools]
        line = "tools: " + ", ".join(tools)
        if lines[at] != line:
            lines[at] = line
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def check():
    bad = []
    for role, info in json.loads(BASE.read_text(encoding="utf-8")).items():
        path = AGENTS / f"{role}.md"
        lines, at = split(path) if path.exists() else ([], None)
        if at is None or rest_sum(lines, at) != info["sum"]:
            bad.append(f".claude/agents/{role}.md")
    print("\n".join(bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit({"apply": apply, "check": check}.get(sys.argv[1] if len(sys.argv) > 1 else "", check)() or 0)
