#!/usr/bin/env python3
"""Áp công tắc của trang Cài đặt team (custom/overrides.json) vào file agent.

  grants.py apply   ghi lại dòng `tools:` và `skills:` của từng agent theo công tắc (chạy trong bước sync)
  grants.py check   file agent mặc định có bị sửa ngoài hai dòng đó không
  grants.py settings  viết .chat/team.settings.json: quyền mặc định của team, cộng quyền dùng mọi MCP server đã thêm

- Tắt (`off`): bỏ công cụ hoặc MCP khỏi `tools:`, bỏ skill khỏi `skills:` (skill được nạp sẵn lúc khởi động).
- Bật (`on`): thêm công cụ hoặc MCP mà vai trò chưa có vào `tools:`.
- Skill bật/tắt không đổi dòng `tools:`. Skill tắt vẫn có tên trong danh sách của Skill tool,
  nhưng team_guard chặn khi teammate gọi nó.

Bản gốc của hai dòng và dấu vân tay phần còn lại nằm trong .claude/defaults.agents.json.
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AGENTS = ROOT / ".claude" / "agents"
BASE = ROOT / ".claude" / "defaults.agents.json"
OVERRIDES = ROOT / "custom" / "overrides.json"
MCP_FILE = ROOT / "custom" / "mcp.json"
SETTINGS = ROOT / ".claude" / "team.settings.json"
GENERATED = ROOT / ".chat" / "team.settings.json"
TOOLS = ("Read", "Grep", "Glob", "Write", "Edit", "Bash", "WebSearch", "WebFetch", "SendMessage")
NAME = re.compile(r"^[a-z][a-z0-9-]{1,30}$")


def read_lines(path):
    return path.read_text(encoding="utf-8").splitlines()


def find(lines, key):
    return next((i for i, x in enumerate(lines) if x.startswith(key + ":")), None)


def items(value):
    return [t.strip() for t in value.split(",") if t.strip()]


def rest_sum(lines):
    """Dấu vân tay mọi dòng trừ `tools:` và `skills:`, vì hai dòng này do công tắc quyết định."""
    kept = [x for x in lines if not x.startswith(("tools:", "skills:"))]
    return hashlib.sha256("\n".join(kept).encode()).hexdigest()


def overrides():
    try:
        data = json.loads(OVERRIDES.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    return data.get("off", {}), data.get("on", {})


def granted(given):
    out = []
    for item in given:
        kind, _, name = str(item).partition(":")
        if kind == "mcp" and NAME.match(name):
            out.append(f"mcp__{name}__*")
        elif kind == "tool" and name in TOOLS:
            out.append(name)
    return out


def blocked(off):
    out = set()
    for item in off:
        kind, _, name = str(item).partition(":")
        if kind == "mcp":
            out.add(f"mcp__{name}__*")
        elif kind == "tool":
            out.add(name)
    return out


def apply():
    base = json.loads(BASE.read_text(encoding="utf-8")) if BASE.exists() else {}
    off_map, on_map = overrides()
    for path in sorted(AGENTS.glob("*.md")):
        role = path.stem
        lines = read_lines(path)
        t_at = find(lines, "tools")
        if t_at is None:
            continue
        s_at = find(lines, "skills")
        if role in base:  # agent mặc định: lấy lại từ bản gốc, không đọc file đã bị ghi đè
            tools = items(base[role]["tools"])
            skills = items(base[role].get("skills", ""))
        else:  # role của project: file vừa được chép mới từ custom/agents, còn nguyên dòng gốc
            tools = items(lines[t_at].split(":", 1)[1])
            skills = items(lines[s_at].split(":", 1)[1]) if s_at is not None else []
        off = off_map.get(role, [])
        tools = [t for t in tools + [g for g in granted(on_map.get(role, [])) if g not in tools] if t not in blocked(off)]
        skills = [s for s in skills if f"skill:{s}" not in off]
        skills += [g.partition(":")[2] for g in on_map.get(role, []) if g.startswith("skill:") and g.partition(":")[2] not in skills]
        if skills and "Skill" not in tools:
            tools.append("Skill")
        tools_line = "tools: " + ", ".join(tools)
        skills_line = "skills: " + ", ".join(skills)
        out = []
        body_line = "**Skills:** use " + ", ".join(f"`{s}`" for s in skills) + "." if skills else None
        has_body = role not in base and any(x.startswith("**Skills:**") for x in lines)
        for i, x in enumerate(lines):
            if role not in base and x.startswith("**Skills:**"):  # dòng nhắc skill trong thân file role của project
                if body_line:
                    out.append(body_line)
                continue
            if role not in base and body_line and not has_body and x.startswith("**Teamwork:**"):
                out += [body_line, ""]
            if i == t_at:
                out.append(tools_line)
                if s_at is None and skills:
                    out.append(skills_line)
            elif i == s_at:
                if skills:
                    out.append(skills_line)
            else:
                out.append(x)
        if out != lines:
            path.write_text("\n".join(out) + "\n", encoding="utf-8")


def check():
    bad = []
    for role, info in json.loads(BASE.read_text(encoding="utf-8")).items():
        path = AGENTS / f"{role}.md"
        lines = read_lines(path) if path.exists() else []
        if find(lines, "tools") is None or rest_sum(lines) != info["sum"]:
            bad.append(f".claude/agents/{role}.md")
    print("\n".join(bad))
    return 1 if bad else 0


def settings():
    """Quyền của team cho lần chạy này. Mọi `deny` và `allow` mặc định giữ nguyên. MCP server do user thêm
    (custom/mcp.json) được cho phép dùng trọn bộ công cụ, để teammate không phải chờ duyệt từng lệnh."""
    data = json.loads(SETTINGS.read_text(encoding="utf-8"))
    try:
        servers = json.loads(MCP_FILE.read_text(encoding="utf-8")).get("mcpServers", {})
    except (OSError, ValueError, AttributeError):
        servers = {}
    allow = data.setdefault("permissions", {}).setdefault("allow", [])
    for name in servers:
        rule = f"mcp__{name}__*"
        if NAME.match(name) and rule not in allow:
            allow.append(rule)
    GENERATED.parent.mkdir(exist_ok=True)
    GENERATED.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    sys.exit({"apply": apply, "check": check, "settings": settings}.get(sys.argv[1] if len(sys.argv) > 1 else "", check)() or 0)
