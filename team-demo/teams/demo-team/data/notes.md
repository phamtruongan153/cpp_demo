# Ghi chú: Hook và MCP của Claude Code

Tra cứu ngày 2026-12-14 từ tài liệu chính thức Claude Code (code.claude.com/docs). Lead tự tra cứu, không phải Anh/Chị cung cấp.

## 1. Hook là gì

- Hook là lệnh chạy tự động tại một sự kiện trong phiên Claude Code, ví dụ trước hoặc sau khi gọi công cụ, khi gửi prompt, khi dừng.
- Hook chạy ngoài hội thoại chính, nên không tốn context, trừ khi nó trả output về cho Claude.
- Nguồn: https://code.claude.com/docs/en/features-overview#understand-how-features-load (tab Hooks)

## 2. Các sự kiện hook chính

- `PreToolUse`: trước khi gọi công cụ. Có thể chặn.
- `PostToolUse`: sau khi công cụ chạy xong. Không chặn được, chỉ báo lại cho Claude.
- `PostToolUseFailure`: khi công cụ lỗi. Không chặn được.
- `UserPromptSubmit`: khi người dùng gửi prompt. Có thể chặn.
- `Stop`, `SubagentStop`, `TeammateIdle`, `TaskCompleted`: có thể ngăn dừng hoặc ngăn đánh dấu hoàn thành.
- `SessionStart`, `SessionEnd`: đầu và cuối phiên. Không chặn được.
- Đây chỉ là các sự kiện chính. Danh sách đầy đủ có trong bảng tại nguồn bên dưới.
- Nguồn: https://code.claude.com/docs/en/hooks#exit-code-2-behavior-per-event

## 3. Cách hook trả kết quả

- Exit 0: không phản đối. Với `PreToolUse`, lệnh vẫn đi qua luồng quyền bình thường, vì exit 0 không tự duyệt.
- Exit 2: chặn hành động (với các sự kiện có thể chặn). Lý do đặt trong stderr.
- Hoặc trả JSON với `hookSpecificOutput.permissionDecision` = `"deny"` và `permissionDecisionReason`.
- Nguồn: https://code.claude.com/docs/en/hooks-guide#hook-output ; https://code.claude.com/docs/en/agent-sdk/claude-code-features#hooks

## 4. Cấu hình và thời gian chờ

- Hook khai báo trong khối `hooks` của settings. Mỗi mục gồm `matcher` (tên công cụ) và danh sách hook kiểu `command`.
- Nguồn: https://code.claude.com/docs/en/plugins/manifest-reference#hooks
- Thời gian chờ mặc định theo tài liệu Agent SDK: 600 giây cho đa số sự kiện, 30 giây cho `UserPromptSubmit`. Con số này lấy từ Agent SDK, chưa kiểm tra lại cho settings.
- Nguồn: https://code.claude.com/docs/en/agent-sdk/hooks#hook-timeout
- Khi `PreToolUse` hết thời gian chờ, Claude Code chặn lệnh gọi công cụ đó.

## 5. MCP là gì

- MCP (Model Context Protocol) cho Claude Code thêm công cụ ngoài bộ công cụ có sẵn, ví dụ tra issue tracker, truy vấn database, điều khiển trình duyệt.
- Công cụ đến từ MCP server. Server chạy trên máy bạn hoặc là dịch vụ hosted.
- Nguồn: https://code.claude.com/docs/en/mcp-quickstart

## 6. Hai kiểu kết nối chính

- `stdio`: chạy một lệnh cục bộ (`command` và `args`).
- `http`: kết nối tới một URL. Cũng có `sse` cho server kiểu cũ.
- Nguồn: https://code.claude.com/docs/en/mcp-quickstart#edit-mcp-json-directly ; https://code.claude.com/docs/en/agent-sdk/mcp#http/sse-servers

## 7. Phạm vi cấu hình (scope)

- `local`: mặc định khi dùng `claude mcp add` không kèm `--scope`.
- `project`: nằm trong file `.mcp.json` ở gốc project, commit được vào repo. Claude Code đọc file này khi khởi động. Lần đầu, Claude Code hỏi duyệt server.
- `user`: dùng chung cho mọi project của máy.
- `managed`: do tổ chức cấp qua `managedMcpServers`. Không thêm được bằng `claude mcp add`.
- Nguồn: https://code.claude.com/docs/en/errors#cannot-add-mcp-server-to-the-managed-scope ; https://code.claude.com/docs/en/mcp-quickstart#edit-mcp-json-directly

## 8. Lệnh thêm và kiểm tra

- Thêm server HTTP: `claude mcp add --transport http <tên> <url>`
- Thêm server stdio: `claude mcp add --transport stdio <tên> -- <lệnh> [tham số]`
- Trong phiên, gõ `/mcp` để xem trạng thái Connected hoặc Failed.
- Nguồn: https://code.claude.com/docs/en/best-practices#connect-the-tools-claude-needs ; https://code.claude.com/docs/en/mcp#option-3-add-a-local-stdio-server ; https://code.claude.com/docs/en/vs-code-guide#connect-to-external-tools-with-mcp

## 9. Chi phí context của MCP

- Tên công cụ và hướng dẫn của server được nạp lúc khởi động. Schema đầy đủ được nạp khi Claude cần. Tool search bật mặc định.
- Server không dùng vẫn tốn một ít context, nên nên tắt những server không cần.
- Nguồn: https://code.claude.com/docs/en/features-overview#understand-how-features-load

## 10. An toàn MCP

- Server có thể chạy lệnh trên máy. Chỉ thêm server đáng tin.
- Server ở scope khác và connector claude.ai nằm ngoài repo. Vì vậy đọc `.mcp.json` không cho thấy mọi server mà phiên có thể dùng.
- Nguồn: https://code.claude.com/docs/en/security#mcp-security

## 11. Hook và MCP cùng lúc

- Hook `PreToolUse` nhận được tên công cụ và thông tin server MCP (`mcp_server`, cần Agent SDK v0.3.274 trở lên).
- Tên công cụ MCP có dạng `mcp__<server>__<tool>`. Matcher và quyền `allow` dùng tên này.
- Nguồn: https://code.claude.com/docs/en/agent-sdk/typescript#pretoolusehookinput ; https://code.claude.com/docs/en/agent-sdk/mcp#quickstart

## Chưa xác minh / câu hỏi mở

- Mới đọc các trang chính, chưa đọc hết. Danh sách sự kiện hook ở mục 2 chưa đầy đủ.
- Số thời gian chờ ở mục 4 lấy từ Agent SDK. Chưa xác nhận cho settings.json.
- Chưa chạy hook hay MCP server thật trên máy này.
