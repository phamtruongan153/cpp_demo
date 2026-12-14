#!/usr/bin/env python3
"""Team guard (PreToolUse): chặn một thành viên dùng thứ đã tắt trong trang Cài đặt team.

Công tắc nằm ở custom/overrides.json, {"off": {"<role>": ["skill:x", "tool:WebSearch", "mcp:y"]}}.
Lead không bị chặn. Không đọc được file thì cho qua. Có hiệu lực ngay, kể cả khi team đang chạy.
"""
import json, os, sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
TOOLS = {"Read", "Grep", "Glob", "Write", "Edit", "WebSearch", "WebFetch"}

try:
    event = json.load(sys.stdin)
    who = event.get("agent_type") or ""
    off = json.loads((ROOT / "custom" / "overrides.json").read_text(encoding="utf-8")).get("off", {}).get(who, [])
    tool, args = event.get("tool_name", ""), event.get("tool_input") or {}
    if tool == "Skill":
        item = "skill:" + str(args.get("skill") or args.get("command") or "")
    elif tool in TOOLS:
        item = "tool:" + tool
    elif tool.startswith("mcp__"):
        item = "mcp:" + tool.split("__")[1]
    else:
        sys.exit(0)
except Exception:
    sys.exit(0)

if who and item in off:
    print(f"Đã tắt '{item}' cho {who} trong Cài đặt team. Bỏ qua phần này và báo lead nếu cần.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
