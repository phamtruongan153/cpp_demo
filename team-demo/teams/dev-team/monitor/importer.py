"""Đọc file nhập (.zip hoặc .md) thành danh sách skill, thành viên, MCP. Chỉ đọc và kiểm tra, không ghi gì.

Không giải nén ra đĩa: mọi thứ đọc thẳng trong bộ nhớ, nên đường dẫn lạ trong zip (../, tuyệt đối) không làm hại được.
Tên mục lấy từ thư mục/file/frontmatter rồi bị bộ lọc tên ở custom-ui.py kiểm lại trước khi ghi.

Định dạng nhận:
  .md đơn   frontmatter `type: skill | teammate | mcp` (không có type: có tools/skills là teammate, còn lại là skill)
  .zip      skills/<tên>/SKILL.md · agents/<tên>.md · mcp.json ({"mcpServers": {...}}) · roles.json (danh sách role)
"""
import io
import json
import posixpath
import re
import shlex
import zipfile

MAX_FILE = 5_000_000      # cả file tải lên
MAX_ENTRY = 300_000       # một file trong zip, sau khi giải nén
MAX_ENTRIES = 300
MAX_TOTAL = 6_000_000     # tổng dung lượng sau giải nén (chống zip bomb)

SECTIONS = {"vai trò": "description", "role": "description", "mô tả": "description", "description": "description",
            "lead giao việc khi": "when", "when": "when", "mindset": "mindset", "teamwork": "teamwork",
            "never": "never", "deliver": "deliver", "được ghi vào": "write", "write": "write",
            "lệnh bash": "bash", "bash": "bash", "lệnh nghiệm thu": "check", "check": "check",
            "tính cách": "persona_text", "personality": "persona_text", "persona": "persona_text"}


def front(text):
    """Tách frontmatter `---` (key: value từng dòng) và phần thân."""
    text = text.lstrip("﻿").replace("\r\n", "\n")
    m = re.match(r"---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return {}, text.strip()
    head = {}
    for line in m.group(1).splitlines():
        k = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if not k:
            continue
        v = k.group(2).strip()
        if v.startswith('"'):
            try:
                v = json.loads(v)
            except ValueError:
                v = v.strip('"')
        elif v.startswith("'"):
            v = v.strip("'")
        head[k.group(1).lower()] = v
    return head, m.group(2).strip()


def items(value):
    return [x.strip() for x in re.split(r"[,\n]", str(value or "")) if x.strip()]


def skill_from(head, body, fallback_name):
    return {"name": head.get("name") or fallback_name, "description": " ".join(str(head.get("description", "")).split()), "body": body}


def role_from(head, body, fallback_name):
    """Thành viên từ một file md: frontmatter + các mục `## Tiêu đề` (cùng khuôn popup chi tiết)."""
    role = {"name": head.get("name") or fallback_name, "description": " ".join(str(head.get("description", "")).split())}
    parts = re.split(r"^##\s+(.+?)\s*$", body, flags=re.M)
    intro, pairs = parts[0].strip(), list(zip(parts[1::2], parts[2::2]))
    got = {}
    for title, content in pairs:
        key = SECTIONS.get(title.strip().lower().rstrip(":"))
        if key:
            got[key] = content.strip()
    if not pairs and intro:      # file agent thường, không có mục: cả thân là cách nghĩ
        got["mindset"] = intro
    role.update(got)
    note = " ".join(str(role.pop("persona_text", "")).split())
    persona = {k: v for k, v in (("voice", head.get("voice", "")), ("catch", head.get("catch", "")), ("text", note)) if v}
    if head.get("traits"):
        persona["traits"] = items(head["traits"])
    for key in ("strict", "brief"):
        if str(head.get(key, "")).isdigit():
            persona[key] = int(head[key])
    if persona:
        role["persona"] = persona
    look = dict(x.split("=", 1) for x in str(head.get("look", "")).split() if "=" in x)
    if look:
        role["look"] = look
    if not role["description"]:
        role["description"] = " ".join(got.get("description", "").split())
    role.setdefault("mindset", role["description"])
    tools, mcp = [], []
    for t in items(head.get("tools")):
        m = re.match(r"^mcp__(.+?)__\*$", t)
        if m:
            mcp.append(m.group(1))
        elif t != "Skill":
            tools.append(t)
    role["tools"] = tools
    role["mcp"] = mcp + [x for x in items(head.get("mcp")) if x not in mcp and x != "(không có)"]
    role["skills"] = [x for x in items(head.get("skills")) if x != "(không có)"]
    return role


def mcp_from(data, problems):
    out = []
    servers = data.get("mcpServers", data) if isinstance(data, dict) else {}
    for name, cfg in (servers.items() if isinstance(servers, dict) else []):
        if not isinstance(cfg, dict) or not cfg.get("command"):
            problems.append(f"MCP '{name}': chỉ nhận server chạy bằng lệnh (có `command`), bỏ qua")
            continue
        args = cfg.get("args") or []
        out.append({"name": name, "command": str(cfg["command"]), "args": [str(a) for a in args] if isinstance(args, list) else shlex.split(str(args))})
    return out


def one_md(name, text, problems):
    """Một file .md đơn: skill, teammate hoặc mcp."""
    head, body = front(text)
    stem = re.sub(r"\.md$", "", posixpath.basename(name), flags=re.I).lower().replace("_", "-").replace(" ", "-")
    kind = head.get("type", "").lower()
    if kind in ("agent", "role", "member", "thành viên"):
        kind = "teammate"
    if not kind:
        kind = "teammate" if ("tools" in head or "skills" in head) else "skill"
    if kind == "mcp":
        if not head.get("command"):
            problems.append(f"{name}: type mcp cần dòng `command:`")
            return None, "mcp"
        return {"name": head.get("name") or stem, "command": head["command"], "args": shlex.split(head.get("args", ""))}, "mcp"
    if kind == "teammate":
        return role_from(head, body, stem), "role"
    return skill_from(head, body, stem), "skill"


def parse(filename, raw):
    """Trả về {"skills": [...], "roles": [...], "mcp": [...], "problems": [...]}; ValueError nếu file không đọc được."""
    if len(raw) > MAX_FILE:
        raise ValueError("File quá lớn (tối đa 5 MB)")
    out = {"skills": {}, "roles": {}, "mcp": {}, "problems": []}
    problems = out["problems"]

    def put(kind, entry, where):
        if not entry:
            return
        if entry["name"] in out[kind]:
            problems.append(f"{where}: trùng tên '{entry['name']}' trong file, lấy bản sau")
        out[kind][entry["name"]] = entry

    lower = filename.lower()
    if lower.endswith(".zip") or raw[:2] == b"PK":
        try:
            zf = zipfile.ZipFile(io.BytesIO(raw))
        except zipfile.BadZipFile:
            raise ValueError("Không đọc được file zip") from None
        infos = [i for i in zf.infolist() if not i.is_dir()]
        if len(infos) > MAX_ENTRIES:
            raise ValueError(f"Zip có quá nhiều file (tối đa {MAX_ENTRIES})")
        if sum(i.file_size for i in infos) > MAX_TOTAL:
            raise ValueError("Zip giải nén ra quá lớn (tối đa 6 MB)")
        for info in infos:
            path = posixpath.normpath(info.filename.replace("\\", "/"))
            parts = path.split("/")
            if parts[0] == "__MACOSX" or any(p.startswith(".") and p != ".mcp.json" for p in parts):
                continue
            base = parts[-1]
            kind = ("skill" if base == "SKILL.md" else "role" if len(parts) > 1 and parts[-2] == "agents" and base.endswith(".md")
                    else "mcp" if base in ("mcp.json", ".mcp.json") else "roles" if base == "roles.json" else None)
            if not kind:
                continue
            if info.file_size > MAX_ENTRY:
                problems.append(f"{path}: file quá lớn, bỏ qua")
                continue
            try:
                text = zf.read(info).decode("utf-8")
            except (UnicodeDecodeError, zipfile.BadZipFile, RuntimeError):
                problems.append(f"{path}: không đọc được (không phải văn bản UTF-8), bỏ qua")
                continue
            if kind == "skill":
                head, body = front(text)
                folder = parts[-2] if len(parts) > 1 and parts[-2] != "skills" else ""
                put("skills", skill_from(head, body, folder), path)
            elif kind == "role":
                head, body = front(text)
                put("roles", role_from(head, body, base[:-3]), path)
            else:
                try:
                    data = json.loads(text)
                except ValueError:
                    problems.append(f"{path}: JSON sai cú pháp, bỏ qua")
                    continue
                if kind == "mcp":
                    for s in mcp_from(data, problems):
                        put("mcp", s, path)
                elif isinstance(data, list):
                    for r in data:
                        if isinstance(r, dict):
                            put("roles", {**r, "name": str(r.get("name", ""))}, path)
    elif lower.endswith((".md", ".markdown", ".txt")):
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            raise ValueError("File md phải là UTF-8") from None
        entry, kind = one_md(filename, text, problems)
        put({"skill": "skills", "role": "roles", "mcp": "mcp"}[kind], entry, filename)
    else:
        raise ValueError("Chỉ nhận file .zip hoặc .md")
    result = {k: list(out[k].values()) for k in ("skills", "roles", "mcp")}
    if not any(result.values()):
        problems.append("Không tìm thấy skill, thành viên hay MCP nào trong file")
    result["problems"] = problems
    return result
