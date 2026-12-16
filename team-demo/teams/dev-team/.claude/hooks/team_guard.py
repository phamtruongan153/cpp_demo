#!/usr/bin/env python3
"""Team guard (PreToolUse): chặn một thành viên làm điều ngoài quyền của vai trò.

Hai lớp, cùng nằm trong custom/ và có hiệu lực ngay, kể cả khi team đang chạy:
1. Công tắc ở custom/overrides.json, {"off": {"<role>": ["skill:x", "tool:WebSearch", "mcp:y"]}}.
2. Phạm vi của vai trò ở custom/roles.json:
   - "write": thư mục hoặc file được ghi, cách nhau bằng dấu phẩy. Để trống = chỉ `results/`.
     `<task-id>` khớp một tên thư mục, `*` khớp trong một thư mục, `**` khớp nhiều cấp.
   - "bash": các lệnh được chạy, mỗi mục là phần đầu của lệnh (ví dụ `pytest`, `git status`).
     Để trống = không chạy được lệnh Bash nào.

Lead không bị chặn. Vai trò không có trong roles.json (agent mặc định) không bị giới hạn phạm vi.
Thành viên mà không đọc được cấu hình thì bị chặn (fail-closed), vì không biết quyền của họ.
"""
import json, os, re, shlex, sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
TOOLS = {"Read", "Grep", "Glob", "Write", "Edit", "Bash", "WebSearch", "WebFetch"}
WRITERS = {"Write", "Edit", "MultiEdit", "NotebookEdit"}
DEFAULT_WRITE = "results/"
# Không kiểm được lệnh con, thay thế lệnh, chuyển hướng ghi file: chặn. `2>&1` là ngoại lệ vô hại.
UNSAFE = re.compile(r"[`<>]|\$\(|\$\{")
SPLIT = re.compile(r"&&|\|\||;|\||&|\n")


class Blocked(Exception):
    """Lý do chặn, in ra cho thành viên đọc."""


def read_json(name, fallback):
    path = ROOT / "custom" / name
    if not path.exists():
        return fallback
    return json.loads(path.read_text(encoding="utf-8"))


def to_regex(entry):
    """Một mục `write` thành regex trên đường dẫn tương đối so với thư mục team."""
    entry = entry.removeprefix("./")
    out, i = "", 0
    while i < len(entry):
        if entry.startswith("**", i):
            out, i = out + ".*", i + 2
        elif entry[i] == "*":
            out, i = out + "[^/]*", i + 1
        elif entry[i] == "<" and ">" in entry[i:]:
            out, i = out + "[^/]+", entry.index(">", i) + 1
        else:
            out, i = out + re.escape(entry[i]), i + 1
    return re.compile("^" + out + (".*" if entry.endswith("/") else "") + "$")


def write_scopes(spec):
    entries = [x.strip().strip("`").strip() for x in re.split(r"[,\n]", spec or DEFAULT_WRITE)]
    # Bỏ mục tuyệt đối hoặc có `..`: không bao giờ mở rộng quyền ra ngoài thư mục team.
    return [e for e in entries if e and not e.startswith("/") and ".." not in e.split("/")]


def check_write(role, args):
    raw = args.get("file_path") or args.get("notebook_path")
    if not raw:
        raise Blocked("không rõ file cần ghi")
    path = Path(str(raw))
    target = os.path.realpath(path if path.is_absolute() else ROOT / path)
    rel = os.path.relpath(target, os.path.realpath(ROOT))
    scopes = write_scopes(role.get("write"))
    if rel.startswith("..") or not any(to_regex(s).match(rel) for s in scopes):
        raise Blocked(f"vai trò chỉ được ghi vào: {', '.join(scopes) or '(không nơi nào)'}. File này là '{rel}'")


def check_bash(role, args):
    allowed = [shlex.split(x) for x in role.get("bash") or [] if str(x).strip()]
    command = str(args.get("command") or "").replace("2>&1", "")
    if not allowed:
        raise Blocked("vai trò này không được chạy lệnh Bash nào")
    if UNSAFE.search(command):
        raise Blocked("lệnh có chuyển hướng, thay thế lệnh hoặc dấu ngoặc ngược nên không kiểm được")
    for part in filter(None, (x.strip() for x in SPLIT.split(command))):
        try:
            words = shlex.split(part)
        except ValueError:
            raise Blocked("lệnh có dấu nháy chưa đóng") from None
        if not words or re.match(r"\w+=", words[0]):
            raise Blocked(f"không kiểm được lệnh '{part}'")
        if not any(words[:len(p)] == p for p in allowed):
            raise Blocked(f"lệnh '{part}' không nằm trong danh sách được chạy: {', '.join(' '.join(p) for p in allowed)}")


def check_switch(who, tool, args):
    off = read_json("overrides.json", {}).get("off", {}).get(who, [])
    if tool == "Skill":
        item = "skill:" + str(args.get("skill") or args.get("command") or "")
    elif tool in TOOLS:
        item = "tool:" + tool
    elif tool.startswith("mcp__"):
        item = "mcp:" + tool.split("__")[1]
    else:
        return
    if item in off:
        raise Blocked(f"đã tắt '{item}' cho {who} trong Cài đặt team")


def check_scope(who, tool, args):
    if tool not in WRITERS and tool != "Bash":
        return
    role = next((r for r in read_json("roles.json", []) if r.get("name") == who), None)
    if role is None:
        return
    (check_bash if tool == "Bash" else check_write)(role, args)


try:
    event = json.load(sys.stdin)
    who = event.get("agent_type") or ""
    tool, args = event.get("tool_name", ""), event.get("tool_input") or {}
except Exception:
    print("Đã chặn vì không đọc được sự kiện công cụ.", file=sys.stderr)
    sys.exit(2)

if who:
    try:
        check_switch(who, tool, args)
        check_scope(who, tool, args)
    except Blocked as why:
        print(f"Bị chặn cho {who}: {why}. Bỏ qua phần này và báo lead nếu cần.", file=sys.stderr)
        sys.exit(2)
    except Exception:
        print(f"Đã chặn vì không đọc được cấu hình quyền của {who}.", file=sys.stderr)
        sys.exit(2)
sys.exit(0)
