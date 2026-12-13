#!/usr/bin/env python3
"""Quality gate (TaskCompleted and TeammateIdle). A finished report must cite a source for every finding and have a `## Not done` section.

Not good enough: exit 2, the reason goes back to the teammate, which keeps working. After MAX_RETURNS
the report is let through so a run never hangs. Every decision is logged in results/review-log.md.
A missing file passes on TeammateIdle (the teammate may not have started yet) and fails on TaskCompleted.
"""
import datetime, json, os, re, sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
RESULTS = ROOT / "results"
LOG = RESULTS / "review-log.md"
FILES = {"researcher": "researcher.md", "writer": "summary.md"}
MAX_RETURNS = 2


def who_and_file(event):
    if event.get("hook_event_name") == "TeammateIdle":
        name = (event.get("teammate_name") or "").split("@")[0]
        return (name, False) if name in FILES else (None, False)
    match = re.match(r"\[REPORT\]\s*([a-z-]+)", event.get("task_subject") or "")
    return (match.group(1), True) if match and match.group(1) in FILES else (None, True)


def problems(name, must_exist):
    path = RESULTS / FILES[name]
    if not path.exists():
        return [f"Chưa có results/{FILES[name]}"] if must_exist else []
    text = path.read_text(encoding="utf-8")
    found = []
    if not re.search(r"^## Not done", text, re.M | re.I):
        found.append("Thiếu mục “## Not done”. Nếu không có gì thì ghi None")
    findings = re.split(r"^### ", re.split(r"^## Recommendations", text, flags=re.M | re.I)[0], flags=re.M)[1:]
    if not findings:
        found.append("Chưa có phát hiện nào. Mỗi phát hiện phải bắt đầu bằng “### ”")
    for item in findings:
        if not re.search(r"Source:\**\s*\S", item):
            found.append(f"“{item.splitlines()[0][:60]}” thiếu dòng Source")
    return found


def main():
    try:
        event = json.load(sys.stdin)
    except ValueError:
        return 0
    name, must_exist = who_and_file(event)
    if not name:
        return 0
    issues = problems(name, must_exist)
    RESULTS.mkdir(exist_ok=True)
    log = LOG.read_text(encoding="utf-8") if LOG.exists() else ""
    returns = sum(1 for line in log.splitlines() if f" {name}" in line and "RETURNED" in line)
    now = datetime.datetime.now().strftime("%H:%M:%S")
    code = 0
    if not issues:
        line = f"- {now} PASSED {name}"
    elif returns >= MAX_RETURNS:
        line = f"- {now} LET THROUGH {name} after {MAX_RETURNS} returns"
    else:
        line, code = f"- {now} RETURNED {name}, round {returns + 1}: {len(issues)} problem(s)", 2
        print("Cần sửa:\n- " + "\n- ".join(issues), file=sys.stderr)
    last = [x for x in log.splitlines() if f" {name}" in x][-1:]
    if not (last and last[0].split(" ", 2)[2:] == line.split(" ", 2)[2:]):
        with LOG.open("a", encoding="utf-8") as out:
            out.write(line + "\n")
    return code


sys.exit(main())
