#!/usr/bin/env python3
"""Demo hook (PreToolUse): write one line per tool call to results/hook-log.txt, with who made it.

It never blocks anything. It exists to show whether the lead's hooks also see the teammates' tool calls:
a teammate's line carries its role name in `who=`; the lead's line says `who=lead`.
"""
import datetime, json, os, sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])

try:
    event = json.load(sys.stdin)
    args = event.get("tool_input") or {}
    who = event.get("agent_type") or event.get("teammate_name") or "lead"
    target = args.get("file_path") or args.get("path") or args.get("skill") or args.get("pattern") or ""
    line = f"{datetime.datetime.now():%H:%M:%S} who={who} tool={event.get('tool_name')} target={str(target)[:80]}"
    (ROOT / "results").mkdir(exist_ok=True)
    with (ROOT / "results" / "hook-log.txt").open("a", encoding="utf-8") as out:
        out.write(line + "\n")
except Exception:
    pass
sys.exit(0)
