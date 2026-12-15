---
name: make-team
description: Project skill, lead only. Creates a new team folder under teams/ from the core layer, then loads its roles from a preset or from the roles the user describes. Use only when the user types /make-team <tên> [preset].
disable-model-invocation: true
---
# Tạo team mới (project skill)

Chỉ làm khi người dùng gõ `/make-team`. Chạy từ thư mục gốc của project (`team-demo/`). Team không cố định: đội hình lấy từ preset hoặc từ lời người dùng.

## 1. Đọc tham số và xác định role
- Tham số đầu là `<tên>` của team. Tham số thứ hai (không bắt buộc) là tên preset.
- Tên phải theo quy tắc: chữ thường không dấu, số, gạch ngang, 2 đến 31 ký tự. Nếu sai, dừng và báo người dùng.
- Nguồn role, theo thứ tự ưu tiên:
  1. Có tham số preset: dùng file `.claude/skills/make-team/presets/<preset>.json`. Nếu file không có, dừng và liệt kê preset bằng `ls .claude/skills/make-team/presets`.
  2. Không có preset nhưng người dùng đã mô tả role (tên, việc, file kết quả): soạn JSON theo đúng khóa ở mục 2.
  3. Không có cả hai: hỏi một câu, cần những role nào và mỗi role làm gì. Không đoán.
- Mỗi role phải có file kết quả trong `results/`.

## 2. Khóa của mỗi role (khi soạn JSON)
Mỗi role là một object với các khóa: `name`, `description`, `when`, `mindset`, `teamwork`, `never`, `deliver`, `tools`, `mcp`, `skills`.
- `tools`: chỉ chọn trong `Read`, `Grep`, `Glob`, `Write`, `Edit`, `Bash`, `WebSearch`, `WebFetch`, `SendMessage`.
- `teamwork`: mỗi dòng một việc theo luật tiếp sức của team: nhận việc từ ai, bàn giao cho ai (`[BÀN GIAO]`), lỗi trả về cho ai (`[TRẢ LẠI]`). Role cuối chuỗi báo lead. Không viết "báo lead khi xong" cho role không ở cuối.
- `mcp` và `skills`: để `[]` nếu không cần. Skill chỉ được chọn nếu đã có sẵn trong team.

## 3. Tạo thư mục team
```bash
python3 monitor/new_team.py <tên>
```
- Nếu script báo lỗi (team đã có, sync lỗi), báo nguyên văn và dừng. Không xóa team cũ.

## 4. Nạp role
Nếu dùng preset:
```bash
python3 teams/<tên>/monitor/make_team.py .claude/skills/make-team/presets/<preset>.json
```
Nếu soạn JSON từ lời người dùng, đưa JSON vào stdin:
```bash
python3 teams/<tên>/monitor/make_team.py <<'JSON'
[ ...danh sách role... ]
JSON
```
- Script ghi role vào `teams/<tên>/`, không ghi vào thư mục gốc.
- Nếu script báo "bỏ qua", báo lại công cụ, MCP hoặc skill nào đã bị loại.
- Nếu script báo lỗi ở một role, báo nguyên văn. Các role trước đó đã được lưu; nói rõ role nào đã có.

## 5. Báo kết quả
- Liệt kê team đã tạo và role đã nạp, kèm việc của từng role.
- Nhắc cách chạy: `cd teams/<tên> && ./run-team.sh`.
- Nếu role cần skill, nói rõ skill đó chưa có trong team mới, vì skill chỉ được chép khi người dùng yêu cầu.
- Kết thúc bằng: `Đã tạo team.`

## Không làm
- Không sửa `core/`, không sửa team khác, không xóa team đã có.
- Không sửa file trong `custom/` của team bằng công cụ Edit.
- Không chép skill từ team khác nếu người dùng chưa yêu cầu.
- Không tự thêm role mà người dùng không nêu.
