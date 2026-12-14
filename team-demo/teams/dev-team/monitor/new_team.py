#!/usr/bin/env python3
"""Tạo một team riêng trong teams/<tên>/: bản sao phần lõi, lớp project để trống.

  python3 monitor/new_team.py <tên>

Mỗi team là một thư mục riêng, chạy bằng ./run-team.sh trong thư mục đó, nên nhiều team
có thể chạy cùng lúc mà không đè lên hộp thư, kết quả, role hay cổng trang Cài đặt team.

Phần lõi được sao chép: script, hook, quyền mặc định, ngôn ngữ, agent và skill mặc định,
skill create-team, mcp.json. Lớp project (role, skill, rule, team.md) bắt đầu trống.
Kết quả, hộp thư, dữ liệu và các file sinh ra từ lớp project không được sao chép.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"^[a-z][a-z0-9-]{1,30}$")
CORE_AGENTS = {"researcher", "writer", "reviewer"}
CORE_SKILLS = {"check-report", "write-report", "run-team", "permission-test"}
CORE_FILES = ["run-team.sh", "custom-ui.py", "CLAUDE.md", "README.md", ".gitignore"]
CORE_CUSTOM_SKILLS = ["create-team"]
EMPTY_TEAM = "# Thành viên thêm (lớp project)\n\nChưa có teammate nào. Dùng /create-team hoặc trang Cài đặt team để thêm.\n"
EMPTY_RULES = "# Rule của project (lớp project)\n\nRule thêm của người dùng. Chưa có rule nào.\n"


def copy_file(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dst)


def copy_tree(src, dst):
    shutil.copytree(src, dst, ignore=shutil.ignore_patterns("__pycache__"), dirs_exist_ok=True)


def create(name):
    team = ROOT / "teams" / name
    if team.exists():
        raise SystemExit(f"Đã có team '{name}' tại {team}")
    for item in CORE_FILES:
        if (ROOT / item).exists():
            copy_file(ROOT / item, team / item)
    copy_tree(ROOT / "monitor", team / "monitor")
    copy_tree(ROOT / "custom-example", team / "custom-example")
    copy_tree(ROOT / ".claude" / "hooks", team / ".claude" / "hooks")
    copy_tree(ROOT / ".claude" / "languages", team / ".claude" / "languages")
    for item in ["defaults.agents.json", "defaults.sha256", "team.settings.json"]:
        copy_file(ROOT / ".claude" / item, team / ".claude" / item)
    for agent in CORE_AGENTS:
        copy_file(ROOT / ".claude" / "agents" / f"{agent}.md", team / ".claude" / "agents" / f"{agent}.md")
    for skill in CORE_SKILLS:
        copy_tree(ROOT / ".claude" / "skills" / skill, team / ".claude" / "skills" / skill)
    for skill in CORE_CUSTOM_SKILLS:
        copy_tree(ROOT / "custom" / "skills" / skill, team / "custom" / "skills" / skill)
    copy_file(ROOT / "custom" / "mcp.json", team / "custom" / "mcp.json")
    (team / "custom" / "roles.json").write_text("[]\n", encoding="utf-8")
    (team / "custom" / "team.md").write_text(EMPTY_TEAM, encoding="utf-8")
    (team / "custom" / "rules.md").write_text(EMPTY_RULES, encoding="utf-8")
    (team / "custom" / "overrides.json").write_text('{"off": {}, "on": {}}\n', encoding="utf-8")
    (team / "data").mkdir(exist_ok=True)
    (team / "secret").mkdir(exist_ok=True)
    (team / "results").mkdir(exist_ok=True)
    subprocess.run(["bash", str(team / "run-team.sh"), "sync"], cwd=team, capture_output=True, text=True, timeout=120)
    return team


def main():
    if len(sys.argv) != 2 or not NAME.match(sys.argv[1]):
        raise SystemExit("Cách dùng: python3 monitor/new_team.py <tên>. Tên chỉ gồm chữ thường không dấu, số và dấu gạch ngang, 2 đến 31 ký tự.")
    team = create(sys.argv[1])
    print(f"Đã tạo team tại {team}")
    print(f"Chạy team: cd {team} && ./run-team.sh")


if __name__ == "__main__":
    main()
