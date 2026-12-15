#!/bin/bash
# ./run-team.sh                 open the screen (watch + chat + settings) and the lead; give orders by typing on the screen
# ./run-team.sh "your order"    same, but start on this order right away
# Language of the team, on any line above: --vi (default), --ja or --en. Example: ./run-team.sh --ja "your order"
# ./run-team.sh test            permission test: do teammates inherit the lead's rules, permissions and hooks?
# ./run-team.sh ui              open the monitor (watch teammates work) and the team settings page
# ./run-team.sh custom on|off|status   switch the example project layer (custom/) on or off
# ./run-team.sh sync            apply the project layer without running the team
# ./run-team.sh verify          defaults untouched? project layer used by the team?
# ./run-team.sh check           see what is missing
cd "$(dirname "$0")" || exit 1

ok() { echo "  OK    $1"; }
no() { echo "  THIẾU $1"; }
EMPTY_RULES='# Rule của project (lớp project)

Rule thêm của người dùng. Chưa có rule nào.'

check() {
  command -v claude >/dev/null && ok "claude ($(claude --version 2>/dev/null))" || no "claude"
  command -v python3 >/dev/null && ok "python3" || no "python3"
  if claude auth status 2>/dev/null | grep -q '"loggedIn": true'; then ok "Đăng nhập Claude Code (Subscription)"; else no "Đăng nhập Claude Code: chạy  claude auth login"; fi
  [[ -n "$ANTHROPIC_API_KEY" || -n "$ANTHROPIC_AUTH_TOKEN" ]] && echo "  LƯU Ý có biến API key trong môi trường; script này sẽ bỏ qua nó khi chạy team"
}

# Project layer: skills in custom/skills/ are copied next to the default skills as NEW folders.
# A copy carries a marker file, so it can be removed later. A name that clashes with a default skill is skipped.
sync_custom() {
  local d name
  for d in .claude/skills/*/; do
    [[ -f "${d}.from-custom" ]] && rm -rf "$d"
  done
  for d in custom/skills/*/; do
    [[ -f "${d}SKILL.md" ]] || continue
    name=$(basename "$d")
    if [[ -e ".claude/skills/$name" ]]; then echo "  BỎ QUA skill '$name': trùng tên với skill mặc định"; continue; fi
    cp -R "$d" ".claude/skills/$name" && touch ".claude/skills/$name/.from-custom" && echo "  Lớp project: đã nạp skill '$name'"
  done
  [[ -f custom-ui.py && -s custom/roles.json ]] && python3 custom-ui.py --sync-agents
  # Project roles: copied as NEW agent files. Names are listed in .claude/.custom-agents so they can be removed later.
  local a f
  if [[ -f .claude/.custom-agents ]]; then
    while read -r a; do
      [[ "$a" =~ ^[a-z][a-z0-9-]+$ ]] && rm -f ".claude/agents/$a.md"
    done < .claude/.custom-agents
  fi
  : > .claude/.custom-agents
  for f in custom/agents/*.md; do
    [[ -f "$f" ]] || continue
    name=$(basename "$f" .md)
    if [[ -e ".claude/agents/$name.md" ]]; then echo "  BỎ QUA role '$name': trùng tên với role mặc định"; continue; fi
    cp "$f" ".claude/agents/$name.md" && echo "$name" >> .claude/.custom-agents && echo "  Lớp project: đã nạp role '$name'"
  done
  python3 monitor/grants.py apply
  python3 monitor/grants.py settings
  if [[ -s custom/rules.md ]] && ! grep -q "Chưa có rule nào" custom/rules.md; then echo "  Lớp project: có rule trong custom/rules.md"; fi
}

custom() {
  local d name
  case "$1" in
    on)
      mkdir -p custom/skills
      for d in custom-example/skills/*/; do
        name=$(basename "$d")
        [[ -e "custom/skills/$name" ]] && { echo "  custom/skills/$name đã có, giữ nguyên"; continue; }
        cp -R "$d" "custom/skills/$name" && echo "  Đã thêm custom/skills/$name"
      done
      if grep -q "Chưa có rule nào" custom/rules.md 2>/dev/null; then
        cp custom-example/rules.md custom/rules.md && echo "  Đã thêm rule mẫu vào custom/rules.md"
      else
        echo "  custom/rules.md đã có nội dung của bạn, giữ nguyên"
      fi
      echo "Chạy ./run-team.sh để team dùng lớp project." ;;
    off)
      for d in custom-example/skills/*/; do
        name=$(basename "$d")
        [[ -d "custom/skills/$name" ]] && rm -rf "custom/skills/$name" && echo "  Đã bỏ custom/skills/$name"
      done
      if cmp -s custom/rules.md custom-example/rules.md; then
        printf '%s\n' "$EMPTY_RULES" > custom/rules.md && echo "  Đã đưa custom/rules.md về trống"
      else
        echo "  custom/rules.md không phải bản mẫu, giữ nguyên"
      fi
      sync_custom ;;
    status|"")
      echo "Skill project:"; ls -1 custom/skills 2>/dev/null | grep -v '^\.gitkeep$' | sed 's/^/  /'
      echo "Rule project:"; sed 's/^/  /' custom/rules.md ;;
    *) echo "Dùng: ./run-team.sh custom on|off|status"; exit 1 ;;
  esac
}

verify() {
  local bad
  echo "1. Phần mặc định (CLAUDE.md, agent, skill mặc định, hook, settings):"
  bad=$(shasum -a 256 -c .claude/defaults.sha256 2>&1 | grep -v ': OK$')
  bad="$bad$(python3 monitor/grants.py check)"
  if [[ -z "$bad" ]]; then ok "không file mặc định nào bị sửa (dòng tools: của agent có thể được cấp thêm trong Cài đặt team)"; else echo "  ĐÃ ĐỔI:"; echo "$bad" | sed 's/^/    /'; fi
  echo "2. Lớp project:"
  local found=0 d
  for d in custom/skills/*/; do [[ -f "${d}SKILL.md" ]] && { echo "  skill: $(basename "$d")"; found=1; }; done
  for d in custom/agents/*.md; do [[ -f "$d" ]] && { echo "  role: $(basename "$d" .md)"; found=1; }; done
  grep -q "Chưa có rule nào" custom/rules.md || { echo "  rule: custom/rules.md"; found=1; }
  [[ $found == 0 ]] && echo "  (trống) chạy ./run-team.sh custom on"
  echo "3. Team có dùng lớp project không (cần chạy ./run-team.sh trước):"
  if [[ ! -f results/summary.md ]]; then no "results/summary.md (chưa chạy team)"; return; fi
  grep -q '^TL;DR:' results/summary.md && ok "summary.md có dòng TL;DR do skill exec-summary" || no "dòng TL;DR trong summary.md"
  grep -E 'who=writer .*exec-summary' results/hook-log.txt >/dev/null 2>&1 && ok "hook-log: writer đã gọi hoặc đọc exec-summary" || no "hook-log: writer chưa gọi exec-summary"
}

# Team language: the flag is removed from the arguments; the default is Vietnamese
LANG_CODE=vi
rest=()
for a in "$@"; do
  case "$a" in
    --vi|--ja|--en) LANG_CODE="${a#--}" ;;
    *) rest+=("$a") ;;
  esac
done
set -- "${rest[@]}"

case "$1" in
  check) check; exit 0 ;;
  custom) custom "$2"; exit 0 ;;
  sync) sync_custom; exit 0 ;;
  ui) exec python3 custom-ui.py "${@:2}" ;;
  verify) verify; exit 0 ;;
esac

# Subscription only: never fall back to an API key or token
unset ANTHROPIC_API_KEY ANTHROPIC_AUTH_TOKEN
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1

if [[ "$1" == "test" ]]; then
  prompt="/permission-test"
else
  prompt="/run-team ${*:-(chế độ chat: chưa có việc, chờ Anh/Chị giao trong chat trên màn hình)}"
fi

# Keep the previous results, never delete them
previous=$(find results -mindepth 1 -maxdepth 1 ! -name .gitkeep 2>/dev/null)
if [[ -n "$previous" ]]; then
  dest="archive/$(date +%Y-%m-%d_%H%M%S)"
  mkdir -p "$dest" && find results -mindepth 1 -maxdepth 1 ! -name .gitkeep -exec mv {} "$dest/" \; && echo "Đã lưu kết quả lần trước vào $dest"
fi
mkdir -p results

sync_custom

# MCP servers added on the settings page (custom/mcp.json), if any
mcp=()
if [[ -f custom/mcp.json ]] && grep -q '"command"' custom/mcp.json; then
  mcp=(--mcp-config custom/mcp.json)
  echo "  Lớp project: nạp MCP server trong custom/mcp.json"
fi

# Chat channel: the lead hears what you type on the screen through the "chat" MCP server
mkdir -p .chat
# CLAUDE.md imports .chat/language.md, so the team speaks the language chosen for this run
cp ".claude/languages/$LANG_CODE.md" .chat/language.md && echo "  Ngôn ngữ team: $LANG_CODE"
python3 monitor/chat.py reset
cat > .chat/mcp.json <<'JSON'
{"mcpServers": {"chat": {"command": "python3", "args": ["monitor/chat.py", "mcp"]}}}
JSON
mcp=(--mcp-config .chat/mcp.json "${mcp[@]}")

chat_rule="You are the lead of the demo team described in CLAUDE.md. Speak the team language from .chat/language.md. \
CHAT: the user types orders on a web screen, not in this terminal. If the order starts with '(chế độ chat', do not start the team yet: call the tool wait_for_message with the ready line given in .chat/language.md. \
When wait_for_message returns an order, run the steps of the run-team skill on that order (confirm, build the team, coordinate, conclude). \
When you have concluded, or when the order is only a question, answer in one or two sentences and call wait_for_message again with message set to that answer. \
Never call wait_for_message while a teammate is still working. New text from the chat that arrives while you work is a new order or a correction: follow it."

# One command: the screen starts with the team and stops with it
if [[ "$1" != "test" ]]; then
  python3 custom-ui.py > .chat/ui.log 2>&1 &
  ui=$!
  trap 'kill $ui 2>/dev/null' EXIT
  sleep 1; grep -m1 'http://' .chat/ui.log
fi
# Settings of this run: the protected team settings plus allow rules for the MCP servers the user added (see monitor/grants.py)
claude --model sonnet --permission-mode default --settings .chat/team.settings.json "${mcp[@]}" \
  --append-system-prompt "$chat_rule" "$prompt"
