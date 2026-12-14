#!/usr/bin/env python3
"""Tạo một team riêng trong teams/<tên>/ từ thư mục core/.

  python3 monitor/new_team.py <tên>

core/ là phần lõi dùng chung: script, hook, quyền nền, CLAUDE.md chung, layer trống.
Team mới chỉ sao chép core/, không đọc gì từ thư mục gốc hay từ team khác.
Sửa core/ rồi tạo team mới thì team mới nhận thay đổi; team đã tạo giữ nguyên.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "core"
NAME = re.compile(r"^[a-z][a-z0-9-]{1,30}$")


def create(name):
    team = ROOT / "teams" / name
    if team.exists():
        raise SystemExit(f"Đã có team '{name}' tại {team}")
    if not CORE.is_dir():
        raise SystemExit(f"Thiếu thư mục lõi {CORE}")
    shutil.copytree(CORE, team, ignore=shutil.ignore_patterns("__pycache__"))
    (team / "data").mkdir(exist_ok=True)
    (team / "secret").mkdir(exist_ok=True)
    (team / "results").mkdir(exist_ok=True)
    done = subprocess.run(["bash", str(team / "run-team.sh"), "sync"], cwd=team, capture_output=True, text=True, timeout=120)
    if done.returncode != 0:
        raise SystemExit(f"Đã tạo {team} nhưng sync lỗi: {done.stderr.strip()}")
    return team


def main():
    if len(sys.argv) != 2 or not NAME.match(sys.argv[1]):
        raise SystemExit("Cách dùng: python3 monitor/new_team.py <tên>. Tên chỉ gồm chữ thường không dấu, số và dấu gạch ngang, 2 đến 31 ký tự.")
    team = create(sys.argv[1])
    print(f"Đã tạo team tại {team}")
    print(f"Chạy team: cd {team} && ./run-team.sh")


if __name__ == "__main__":
    main()
