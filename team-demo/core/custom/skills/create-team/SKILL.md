---
name: create-team
description: Project skill, lead only. Creates a team of roles described by the user (any team, not a fixed one) in the project layer. Use only when the user types /create-team.
disable-model-invocation: true
---
# Tạo team theo yêu cầu (project skill)

Chỉ làm khi người dùng gõ `/create-team`. Team không cố định: lấy đội hình từ lời người dùng.

## 1. Xác định team
- Nếu người dùng đã kể số role và việc của từng role, dùng luôn.
- Nếu chưa rõ, hỏi một câu: cần những role nào và mỗi role làm gì. Không đoán.
- Mỗi role phải có việc riêng và có file kết quả trong `results/`. Role không có file kết quả thì không được kiểm tra chất lượng.

## 2. Soạn danh sách role (JSON)
Mỗi role là một object với các khóa:

- `name`: chữ thường không dấu, số, gạch ngang, 2 đến 31 ký tự. Không trùng tên role mặc định của team (nếu có).
- `description`: một câu về việc của role.
- `when`: điều kiện lead giao việc cho role.
- `mindset`: cách role nghĩ và làm việc.
- `teamwork`: quy tắc báo cáo và phối hợp, mỗi dòng một ý.
- `never`: việc role không được làm.
- `deliver`: file kết quả, ví dụ `` `results/<name>.md` ``. Nếu có nhiều mục, mỗi mục là `### ...` kèm dòng `Source:`, và cuối file có `## Not done`. Cổng chất lượng kiểm tra đúng các quy tắc này.
- `tools`: chỉ được chọn trong `Read`, `Grep`, `Glob`, `Write`, `Edit`, `Bash`, `WebSearch`, `WebFetch`, `SendMessage`. Chỉ cấp `Bash` cho role cần chạy lệnh (ví dụ dev, devops, qa).
- `mcp`: tên server trong `custom/mcp.json`. Để `[]` nếu không cần.
- `skills`: tên skill có sẵn trong `custom/skills/` hoặc `.claude/skills/`. Để `[]` nếu không cần.

Ví dụ một team viết tài liệu có hai role (chỉ là ví dụ, không phải team mặc định):

```json
[
  {
    "name": "outliner",
    "description": "Lập dàn ý cho tài liệu từ yêu cầu của lead.",
    "when": "lead có yêu cầu viết tài liệu mới",
    "mindset": "Dàn ý ngắn, mỗi mục nêu rõ nội dung cần có.",
    "teamwork": "Báo lead khi xong dàn ý.",
    "never": "viết nội dung chi tiết của tài liệu",
    "deliver": "`results/outline.md`. Mỗi mục là `### <tên mục>` kèm dòng `Source:`. Cuối file có `## Not done`.",
    "tools": ["Read", "Grep", "Glob", "Write"],
    "mcp": [],
    "skills": []
  }
]
```

## 3. Chạy script
Đưa danh sách JSON vào script bằng Bash, từ thư mục gốc của project:

```bash
python3 monitor/make_team.py <<'JSON'
[ ...danh sách role... ]
JSON
```

- Nếu script báo lỗi, báo nguyên văn cho người dùng. Các role trước lỗi đã được lưu; nói rõ role nào đã có.
- Nếu script báo "bỏ qua", nghĩa là công cụ, MCP hoặc skill không hợp lệ đã bị loại. Nói cho người dùng biết và hỏi có muốn sửa không.
- Không tự sửa file trong `custom/` bằng công cụ Edit.

## 4. Báo kết quả
- Liệt kê các role đã tạo và việc của từng role.
- Nhắc chạy lại `./run-team.sh` để nạp team mới.
- Kết thúc bằng: `Đã tạo team.`
