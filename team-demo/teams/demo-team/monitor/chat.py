#!/usr/bin/env python3
"""Chat của team: đưa việc người dùng gõ trên màn hình tới lead.

  chat.py mcp     MCP server có một công cụ, wait_for_message: lead đứng chờ tới khi người dùng viết
  chat.py hook    hook của Claude Code: đưa tin nhắn viết trong lúc lead đang làm việc
  chat.py reset   làm trống chat trước mỗi lần chạy mới

Tin nhắn nằm trong .chat/ của project này. Không gửi gì ra ngoài máy.
"""
import contextlib, fcntl, json, sys, threading, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOX = ROOT / ".chat"
INBOX, CURSOR = BOX / "inbox.jsonl", BOX / "read.txt"


@contextlib.contextmanager
def locked():
    BOX.mkdir(exist_ok=True)
    with (BOX / "lock").open("w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def _messages():
    return [json.loads(x) for x in INBOX.read_text(encoding="utf-8").splitlines() if x.strip()] if INBOX.exists() else []


def _cursor():
    try:
        return int(CURSOR.read_text())
    except (FileNotFoundError, ValueError):
        return 0


def post(text):
    with locked():
        with INBOX.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"t": int(time.time() * 1000), "text": text}, ensure_ascii=False) + "\n")


def history():
    with locked():
        done = _cursor()
        return [{**m, "read": i < done} for i, m in enumerate(_messages())]


def take():
    """Tin chưa đọc; từ giờ coi là đã đọc."""
    with locked():
        msgs, done = _messages(), _cursor()
        if len(msgs) > done:
            CURSOR.write_text(str(len(msgs)))
        return [m["text"] for m in msgs[done:]]


def working():
    """Teammate còn đang làm. Lúc lead đứng chờ người dùng thì không nghe được họ."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import events
        current = events.run("latest")
        if not current:
            return []
        return [m["name"] for m in current.snapshot()["members"] if m["name"] not in ("lead", "human") and m["state"] in ("busy", "think", "ask")]
    except Exception:
        return []


def reset():
    with locked():
        for name in ("inbox.jsonl", "read.txt", "ready.txt"):
            (BOX / name).unlink(missing_ok=True)


def hook():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return
    if event.get("agent_id") or event.get("hook_event_name") not in ("Stop", "PostToolUse"):
        return
    texts = take()
    if not texts:
        return
    note = "Anh/Chị vừa viết thêm trong chat của team. Hãy xử lý:\n" + "\n".join(texts)
    if event["hook_event_name"] == "Stop":
        print(json.dumps({"decision": "block", "reason": note}, ensure_ascii=False))
    else:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": note}}, ensure_ascii=False))


TOOL = {"name": "wait_for_message", "title": "Chờ việc trong chat",
        "description": "Stand by until the user writes in the team chat on the monitor page, then return what was written. "
                       "It may take minutes; just wait. `message` is shown in the chat first. Never call it while a teammate is working.",
        "inputSchema": {"type": "object", "properties": {"message": {"type": "string", "description": "What to say in the chat before waiting"}}},
        "annotations": {"readOnlyHint": True, "openWorldHint": False}}


def serve():
    out, cancelled = threading.Lock(), set()

    def send(obj):
        with out:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", **obj}, ensure_ascii=False) + "\n")
            sys.stdout.flush()

    def reply(rid, body):
        send({"id": rid, "result": {"content": [{"type": "text", "text": body}]}})

    def wait(rid, token):
        beat = time.time()
        busy = working()
        if busy:
            return reply(rid, "Các thành viên còn đang làm việc: " + ", ".join(busy) + ". Đừng chờ ở đây. Hãy kết thúc lượt nói; khi họ báo cáo, bạn sẽ được đánh thức.")
        while rid not in cancelled:
            texts = take()
            if texts:
                return reply(rid, "Việc Anh/Chị giao (từ chat của team):\n" + "\n".join(texts))
            if token is not None and time.time() - beat > 20:
                beat = time.time()
                send({"method": "notifications/progress", "params": {"progressToken": token, "progress": int(beat), "message": "Đang chờ việc"}})
            time.sleep(.3)

    for raw in sys.stdin:
        try:
            msg = json.loads(raw)
        except ValueError:
            continue
        rid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
        if method == "initialize":
            send({"id": rid, "result": {"protocolVersion": params.get("protocolVersion", "2025-06-18"), "capabilities": {"tools": {}}, "serverInfo": {"name": "chat", "version": "1.0.0"}}})
        elif method == "ping":
            send({"id": rid, "result": {}})
        elif method == "tools/list":
            send({"id": rid, "result": {"tools": [TOOL]}})
        elif method == "tools/call" and params.get("name") == "wait_for_message":
            threading.Thread(target=wait, args=(rid, (params.get("_meta") or {}).get("progressToken")), daemon=True).start()
        elif method == "notifications/cancelled":
            cancelled.add(params.get("requestId"))
        elif rid is not None:
            send({"id": rid, "error": {"code": -32601, "message": "Method not found"}})


if __name__ == "__main__":
    {"mcp": serve, "hook": hook, "reset": reset}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit(__doc__))()
