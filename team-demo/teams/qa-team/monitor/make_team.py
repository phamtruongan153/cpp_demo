#!/usr/bin/env python3
"""Tạo team từ danh sách role viết bằng JSON, qua cùng hàm lưu role của trang Cài đặt team.

  python3 monitor/make_team.py < roles.json
  python3 monitor/make_team.py roles.json

Đầu vào là một mảng JSON, mỗi phần tử là một role với các khóa: name, description, when,
mindset, teamwork, never, deliver, tools, mcp, skills. Role cùng tên sẽ bị ghi đè.
Công cụ, MCP hoặc skill không hợp lệ bị bỏ qua và được báo lại. Lỗi ở một role dừng việc tạo;
các role trước đó đã được lưu.
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_ui():
    """Nạp custom-ui.py như một module để dùng save_role và các hàm kiểm tra của trang Cài đặt team."""
    spec = importlib.util.spec_from_file_location("custom_ui", ROOT / "custom-ui.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_roles(argv):
    source = Path(argv[1]).read_text(encoding="utf-8") if len(argv) > 1 else sys.stdin.read()
    roles = json.loads(source)
    if not isinstance(roles, list) or not roles:
        raise SystemExit("Đầu vào phải là mảng JSON gồm ít nhất một role.")
    return roles


def report_dropped(ui, role, saved):
    """Báo những công cụ, MCP, skill mà save_role đã bỏ vì không hợp lệ."""
    asked = {
        "công cụ": set(role.get("tools") or []),
        "MCP": set(role.get("mcp") or []),
        "skill": set(role.get("skills") or []),
    }
    kept = {
        "công cụ": set(saved["tools"]),
        "MCP": set(saved["mcp"]),
        "skill": set(saved["skills"]),
    }
    for label, names in asked.items():
        dropped = sorted(names - kept[label])
        if dropped:
            print(f"  bỏ qua {label} không hợp lệ: {', '.join(dropped)}")


def main():
    roles = read_roles(sys.argv)
    ui = load_ui()
    for role in roles:
        name = role.get("name")
        try:
            ui.save_role(dict(role))
        except ValueError as error:
            print(f"Lỗi ở role '{name}': {error}. Các role trước đó đã được lưu.")
            raise SystemExit(1)
        saved = next(r for r in ui.load_roles() if r["name"] == name)
        print(f"Đã tạo role: {name}")
        report_dropped(ui, role, saved)
    done = subprocess.run(["bash", str(ROOT / "run-team.sh"), "sync"], cwd=ROOT, capture_output=True, text=True, timeout=120)
    print(done.stdout.strip() or done.stderr.strip())
    if done.returncode != 0:
        raise SystemExit(done.returncode)


if __name__ == "__main__":
    main()
