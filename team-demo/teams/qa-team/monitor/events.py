"""Đọc transcript mà Claude Code đã ghi sẵn trên máy, để cho thấy team đang làm gì.

Mỗi lần chạy có một file của lead (<session>.jsonl) và mỗi teammate một file
(<session>/subagents/agent-a<tên>-<hex>.jsonl, kèm .meta.json có màu). Module này chỉ đọc,
không ghi gì, không gửi gì ra ngoài.
"""
import json, re, threading, time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRANSCRIPTS = Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
AGENT_FILE = re.compile(r"^agent-a(.+)-[0-9a-f]{16}$")
COMMAND = re.compile(r"<command-name>/(run-team|permission-test)</command-name>")
ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
SKIP_TEXT = ("<", "Another Claude session", "[", "Base directory", "Stop hook")
ALIAS = {"team-lead": "lead", "main": "lead", "*": "all"}


def who(name):
    name = str(name or "").split("@")[0]
    return ALIAS.get(name, name)


def millis(stamp):
    return int(datetime.fromisoformat(stamp.replace("Z", "+00:00")).timestamp() * 1000)


def base(path):
    return Path(str(path or "")).name


def host(url):
    text = str(url or "")
    return re.sub(r"^https?://(www\.)?", "", text).split("/")[0] or text


def describe(tool, args):
    """Một lần gọi công cụ -> (biểu tượng, câu mô tả tiếng Việt)."""
    if tool == "Skill":
        return "skill", f"Mở skill: {args.get('skill') or args.get('command') or ''}".strip()
    if tool == "Read":
        return "read", f"Đọc {base(args.get('file_path'))}"
    if tool in ("Write", "Edit"):
        return "write", f"Ghi {base(args.get('file_path'))}"
    if tool in ("Grep", "Glob"):
        return "search", "Tìm trong tài liệu"
    if tool == "Bash":
        return "tool", "Chạy lệnh trên máy"
    if tool == "WebSearch":
        return "search", f"Tìm trên mạng: {str(args.get('query', ''))[:60]}"
    if tool == "WebFetch":
        return "search", f"Đọc trang: {host(args.get('url'))}"
    if tool.startswith("mcp__"):
        parts = tool.split("__")
        return "plug", f"Dùng {parts[1]}: {parts[-1]}"
    return "tool", tool


class Run:
    """Một lần chạy: transcript của lead cộng một transcript cho mỗi teammate."""

    def __init__(self, lead):
        self.lead, self.id = lead, lead.stem
        self.offsets, self.events, self.seen, self.colors, self.last = {}, [], set(), {}, {}
        self.start, self.order = None, ""
        self.lock = threading.Lock()

    def poll(self):
        with self.lock:
            if self.lead.exists():
                self.read(self.lead, "lead")
            for path in sorted((self.lead.with_suffix("") / "subagents").glob("agent-a*.jsonl")):
                match = AGENT_FILE.match(path.stem)
                if not match:
                    continue
                name = who(match.group(1))
                if name not in self.colors:
                    self.colors[name] = self.color(path)
                self.read(path, name)

    @staticmethod
    def color(path):
        try:
            return json.loads(path.with_suffix(".meta.json").read_text(encoding="utf-8")).get("color")
        except (OSError, ValueError):
            return None

    def read(self, path, actor):
        offset = self.offsets.get(path, 0)
        with path.open("rb") as f:
            f.seek(offset)
            chunk = f.read()
        end = chunk.rfind(b"\n") + 1
        self.offsets[path] = offset + end
        for raw in chunk[:end].splitlines():
            if b'"type":"user"' not in raw and b'"type":"assistant"' not in raw:
                continue
            try:
                line = json.loads(raw)
                if line.get("type") in ("user", "assistant") and line.get("timestamp"):
                    self.parse(line, actor)
            except (ValueError, KeyError, TypeError, AttributeError):
                continue

    def add(self, kind, stamp, actor, key, **data):
        if key in self.seen:
            return
        self.seen.add(key)
        self.events.append({"kind": kind, "t": stamp, "actor": actor, **data})

    def say(self, stamp, sender, to, text, key, **data):
        text = str(text).strip()
        if text:
            self.add("message", stamp, sender, key, to=to, text=text[:1500], **data)

    def parse(self, line, actor):
        stamp, uid, message = millis(line["timestamp"]), line.get("uuid"), line["message"]
        content = message.get("content")
        self.last[actor] = (line["type"], message.get("stop_reason"), stamp)
        if line["type"] == "user":
            if isinstance(content, str):
                if actor == "lead" and content.startswith("<command-message>") and COMMAND.search(content):
                    args = ARGS.search(content)
                    self.start, self.order = stamp, (args.group(1).strip() if args else "")
                    self.add("start", stamp, "human", uid, text=self.order or "(dùng việc mặc định)")
                elif actor == "lead" and not line.get("isMeta") and not content.startswith(SKIP_TEXT):
                    self.say(stamp, "human", "lead", content, uid)
                return
            for part in content or []:
                if part.get("type") == "tool_result":
                    self.add("done", stamp, actor, "done" + part["tool_use_id"], id=part["tool_use_id"], error=bool(part.get("is_error")))
                elif part.get("type") == "text" and actor == "lead" and not line.get("isMeta") and not part["text"].startswith(SKIP_TEXT):
                    self.say(stamp, "human", "lead", part["text"], uid)
            return
        for part in content if isinstance(content, list) else []:
            if part.get("type") == "tool_use":
                tool, args, key = part["name"], part.get("input") or {}, part["id"]
                if tool == "mcp__chat__wait_for_message":
                    self.add("work", stamp, actor, key, id=key, icon="wait", label="Chờ lệnh của bạn", tool=tool)
                    self.say(stamp, "lead", "human", args.get("message") or "", (key, "say"))
                elif tool == "SendMessage":
                    if isinstance(args.get("message"), str):
                        self.say(stamp, actor, who(args.get("to") or args.get("recipient")), args["message"], key, summary=args.get("summary", ""))
                elif tool in ("Agent", "Task") and (args.get("name") or args.get("subagent_type")):
                    self.say(stamp, actor, who(args.get("name") or args.get("subagent_type")),
                             "Giao việc: " + str(args.get("description") or ""), key, detail=str(args.get("prompt") or "")[:1500])
                else:
                    icon, label = describe(tool, args)
                    self.add("work", stamp, actor, key, id=key, icon=icon, label=label, tool=tool)
            elif part.get("type") == "text" and part.get("text", "").strip():
                if actor == "lead":
                    self.say(stamp, "lead", "human", part["text"], (uid, "text"))
                else:
                    self.add("note", stamp, actor, (uid, "note"), text=part["text"].strip()[:400])
        if message.get("stop_reason") == "end_turn":
            self.add("rest", stamp, actor, (uid, "rest"))

    def snapshot(self):
        with self.lock:
            events = sorted(self.events, key=lambda e: e["t"])
            now = int(time.time() * 1000)
            members, pending = {}, {}
            for e in events:
                m = members.setdefault(e["actor"], {"name": e["actor"], "color": self.colors.get(e["actor"]), "actions": 0, "last": e["t"], "state": "rest", "label": ""})
                m["last"] = e["t"]
                if e["kind"] == "message" and e.get("to") == "lead" and e["actor"] != "lead":
                    m["filed"] = True
                if e["kind"] == "work":
                    m["filed"] = False
                    pending[e["id"]] = e
                    m["actions"] += 1
                    m["label"] = e["label"]
                elif e["kind"] == "done":
                    pending.pop(e["id"], None)
            members.pop("human", None)
            for name, m in members.items():
                mine = [p for p in pending.values() if p["actor"] == name]
                standby = [p for p in mine if p.get("tool") == "mcp__chat__wait_for_message"]
                m["standby"] = bool(standby) and len(standby) == len(mine)
                if m["standby"]:
                    m["label"], m["state"] = "Chờ lệnh của bạn", "ready"
                elif mine and now - m["last"] < 600_000:
                    latest = max(mine, key=lambda p: p["t"])
                    m["label"], m["state"] = latest["label"], "busy" if now - latest["t"] < 90_000 else "ask"
                else:
                    kind, stop, stamp = self.last.get(name, (None, None, 0))
                    if (kind == "user" or (kind == "assistant" and stop != "end_turn")) and now - stamp < 180_000:
                        m["label"], m["state"] = "Đang nghĩ bước tiếp theo", "think"
                    elif name != "lead" and m.get("filed"):
                        m["state"] = "filed"
                    else:
                        m["state"] = "rest"
            shown = [e for e in events if e["kind"] not in ("done", "rest")][-500:]
            return {"id": self.id, "start": self.start, "order": self.order, "now": now, "events": shown, "members": list(members.values())}


_runs, _cmds, _lock = {}, {}, threading.Lock()


def command_of(path):
    """/run-team hoặc /permission-test nếu session này là một lần chạy team, ngược lại None."""
    if path not in _cmds:
        found = None
        with path.open("r", encoding="utf-8", errors="ignore") as f:
            for _ in range(40):
                match = COMMAND.search(f.readline())
                if match:
                    found = "/" + match.group(1)
                    break
        _cmds[path] = found
    return _cmds[path]


def sessions(limit=12):
    out = []
    if not TRANSCRIPTS.exists():
        return out
    for path in sorted(TRANSCRIPTS.glob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True):
        command = command_of(path)
        if command:
            team = path.with_suffix("") / "subagents"
            out.append({"id": path.stem, "mtime": int(path.stat().st_mtime * 1000), "command": command,
                        "members": len(list(team.glob("agent-a*.jsonl"))) if team.exists() else 0})
            if len(out) >= limit:
                break
    return out


def run(session_id):
    """Run theo id; 'latest' hoặc rỗng là lần chạy mới nhất. None nếu chưa có."""
    if not session_id or session_id == "latest":
        found = sessions(1)
        if not found:
            return None
        session_id = found[0]["id"]
    if not re.match(r"^[0-9a-f-]{36}$", session_id):
        return None
    path = TRANSCRIPTS / f"{session_id}.jsonl"
    if not path.exists():
        return None
    with _lock:
        current = _runs.setdefault(session_id, Run(path))
    current.poll()
    return current
