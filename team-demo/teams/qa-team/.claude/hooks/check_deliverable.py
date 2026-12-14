#!/usr/bin/env python3
"""Quality gate (TaskCompleted and TeammateIdle). The gate finds the file a role delivers, read from the **Deliver:** line of its agent file.

A file under results/ is a report: it must cite a source for every finding and have a `## Not done` section.
A file elsewhere (for example docs/tasks/<task-id>/dev.md) only has to exist and not be empty: its format is set by its role.
Where the Deliver line has a placeholder such as <task-id>, the newest file matching it is checked.

Not good enough: exit 2, the reason goes back to the teammate, which keeps working. After MAX_RETURNS
the report is let through so a run never hangs. Every decision is logged in results/review-log.md.
A missing file passes on TeammateIdle (the teammate may not have started yet) and fails on TaskCompleted.
"""
import datetime, json, os, re, sys
from pathlib import Path

ROOT = Path(os.environ.get("CLAUDE_PROJECT_DIR") or Path(__file__).resolve().parents[2])
RESULTS = ROOT / "results"
LOG = RESULTS / "review-log.md"
MAX_RETURNS = 2
AGENTS = ROOT / ".claude" / "agents"
DELIVER = re.compile(r"^\*\*Deliver:\*\*(.*)$", re.M)
PATH = re.compile(r"(?:results|docs|plans)/[^\s`'\",;:()]+?\.md(?!\w)")


def deliver_patterns(name):
    """Paths a role delivers, placeholders <...> turned into *. Empty: not a role, or the role delivers no file
    (the reviewer), so the gate does not check it."""
    if not re.fullmatch(r"[a-z][a-z0-9-]{1,30}", name or ""):
        return []
    path = AGENTS / f"{name}.md"
    line = DELIVER.search(path.read_text(encoding="utf-8")) if path.exists() else None
    if not line:
        return []
    return [re.sub(r"<[^>]*>", "*", found) for found in PATH.findall(line.group(1))]


def newest(patterns):
    """The most recently changed file matching any pattern, or None."""
    found = [p for pattern in patterns for p in ROOT.glob(pattern) if p.is_file()]
    return max(found, key=lambda p: p.stat().st_mtime) if found else None


def who_and_file(event):
    if event.get("hook_event_name") == "TeammateIdle":
        name = (event.get("teammate_name") or "").split("@")[0]
        return (name, False) if deliver_patterns(name) else (None, False)
    match = re.match(r"\[REPORT\]\s*([a-z][a-z0-9-]*)", event.get("task_subject") or "")
    name = match.group(1) if match else None
    return (name, True) if deliver_patterns(name) else (None, True)


def problems(path, label, must_exist):
    if path is None:
        return [f"Chưa có file: {label}"] if must_exist else []
    text = path.read_text(encoding="utf-8")
    if path.relative_to(ROOT).parts[0] != "results":
        return [] if text.strip() else [f"File rỗng: {path.relative_to(ROOT)}"]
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
    patterns = deliver_patterns(name)
    issues = problems(newest(patterns), ", ".join(patterns), must_exist)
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
