#!/usr/bin/env python3
"""Hook UserPromptSubmit: giữ lệnh đầu tiên cho tới khi mọi MCP server đã kết nối.

Teammate chỉ nhận công cụ đã kết nối lúc lead bắt đầu lượt. Không chờ thì lead có thể gọi
wait_for_message (hoặc teammate cần MCP) trước khi server sẵn sàng.
"""
import json, re, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MARK = ROOT / ".chat" / "ready.txt"
LOGS = Path.home() / "Library" / "Caches" / "claude-cli-nodejs" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
LIMIT = 45


def connected(server, session):
    for path in sorted((LOGS / f"mcp-logs-{server}").glob("*.jsonl"), reverse=True)[:3]:
        text = path.read_text(encoding="utf-8", errors="ignore")
        if session in text:
            return "Successfully connected" in text
    return False


def main():
    event = json.load(sys.stdin)
    session = event.get("session_id") or ""
    if event.get("agent_id") or not session or (MARK.exists() and MARK.read_text() == session):
        return
    MARK.parent.mkdir(exist_ok=True)
    MARK.write_text(session)
    waiting = list(json.loads((ROOT / ".chat" / "mcp.json").read_text(encoding="utf-8"))["mcpServers"])
    end = time.time() + LIMIT
    while True:
        waiting = [s for s in waiting if not connected(s, session)]
        if not waiting or time.time() > end:
            break
        time.sleep(.5)
    time.sleep(2)  # để công cụ cuối cùng kịp đăng ký
    if waiting:
        print(f"Chưa kết nối được: {', '.join(waiting)}. Nói với Anh/Chị bằng một câu ngắn, rồi làm tiếp mà không có phần đó.")


try:
    main()
except Exception:
    time.sleep(8)
