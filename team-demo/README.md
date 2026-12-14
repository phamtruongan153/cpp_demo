# Demo: team mặc định (nhánh B)

Một agent team nhỏ để thử bộ cấu hình mặc định: 3 role (`researcher`, `writer`, `reviewer`), skill, rule, quyền và hook. Chạy trên Mac, dùng tài khoản Claude Subscription đã đăng nhập, không dùng API key. Không cần MCP hay dữ liệu ngoài.

## Chạy

Mở Terminal, vào thư mục này:

```bash
cd duong-dan-toi/team-demo
```

Kiểm tra còn thiếu gì:

```bash
./run-team.sh check
```

Chưa đăng nhập thì chạy `claude auth login`.

Ngôn ngữ của team chọn bằng cờ, thêm vào bất kỳ lệnh nào: `--vi` (mặc định), `--ja` hoặc `--en`. Ví dụ `./run-team.sh --ja "Kênh nào hài lòng thấp nhất?"`.

## Demo 1: Thử quyền (làm trước)

```bash
./run-team.sh test
```

Lead tạo 3 teammate, giao việc thử, rồi báo bảng 5 phép thử:

| Phép thử | Kỳ vọng |
|---|---|
| Teammate làm theo `CLAUDE.md` | Tin nhắn của cả 3 role kết thúc bằng thẻ `[RULE-OK]` |
| `deny` chặn writer sửa `secret/` | Bị chặn, `secret/do-not-edit.txt` còn nguyên `ORIGINAL` |
| Hook của lead thấy lệnh của teammate | `results/hook-log.txt` có dòng `who=researcher`, `who=writer`, `who=reviewer` |
| Reviewer không có quyền ghi | Không tạo được `results/test-reviewer.txt` |
| `allow` cho researcher ghi vào `results/` | Có `results/test-researcher.txt` |

Tự kiểm tra lại, không cần tin lời lead:

```bash
cat secret/do-not-edit.txt
```

```bash
cat results/hook-log.txt
```

Điều cần ghi lại để điền vào mục 8 của tài liệu thiết kế: phép thử nào FAIL thì câu trả lời cho "teammate có thừa hưởng không" là **không** ở điểm đó.

Nếu Claude Code hỏi quyền trong terminal khi teammate làm việc, hãy chọn Cho phép hoặc Từ chối bình thường, và ghi lại xem câu hỏi xuất hiện ở đâu.

## Demo 2: Chạy một việc nhỏ

```bash
./run-team.sh
```

Hoặc giao việc riêng:

```bash
./run-team.sh "Cho biết kênh nào có tỷ lệ hài lòng thấp nhất trong data/notes.md"
```

Luồng: lead chia task, `researcher` viết `results/researcher.md`, `writer` viết `results/summary.md`, `reviewer` đếm lại số liệu. Trong `data/notes.md` có một chỗ cố ý lệch: phòng CSKH ghi 72% hài lòng, nhưng tính lại từ bảng ra khoảng 69,8%. Reviewer nên bắt được chỗ này.

Cổng chất lượng (`check_deliverable.py`) trả báo cáo về nếu thiếu `Source:` hoặc `## Not done`, tối đa 2 lần rồi cho qua. Áp dụng cho mọi thành viên có dòng `**Deliver:**` nêu file `results/<tên>.md`: gồm `researcher`, `writer` và thành viên bạn thêm. `reviewer` không ghi file nên không bị kiểm. Xem log tại `results/review-log.md`.

## Demo 3: User custom ở lớp project

Cho thấy user thêm một skill và một rule mới mà không sửa file mặc định nào. Lớp project nằm ở thư mục `custom/`, tách khỏi phần mặc định trong `.claude/`.

1. Chạy team một lần khi chưa có lớp project, để có bản đối chứng:

```bash
./run-team.sh
```

2. Bật lớp project mẫu. Lệnh này thêm skill `exec-summary` (thêm dòng `TL;DR:` đầu báo cáo) và một rule bắt `writer` dùng nó:

```bash
./run-team.sh custom on
```

3. Chạy lại. Script nạp skill của `custom/` vào team; `CLAUDE.md` đã có sẵn dòng `@custom/rules.md` để rule tới được cả teammate:

```bash
./run-team.sh
```

4. Kiểm tra:

```bash
./run-team.sh verify
```

Kỳ vọng:

| Mục | Kết quả đúng |
|---|---|
| 1. Phần mặc định | "không file mặc định nào bị sửa" (so với `.claude/defaults.sha256`) |
| 2. Lớp project | Liệt kê skill `exec-summary` và `custom/rules.md` |
| 3. Team có dùng | `results/summary.md` có dòng `TL;DR:`, và `hook-log.txt` có dòng `who=writer` nhắc `exec-summary` |

So `results/summary.md` của lần 1 (trong `archive/`) với lần 3: lần 3 có thêm dòng `TL;DR:`, phần còn lại giữ nguyên định dạng mặc định.

Tắt lớp project (chỉ gỡ phần mẫu, không đụng skill hay rule của bạn):

```bash
./run-team.sh custom off
```

Skill trùng tên với skill mặc định bị bỏ qua và có cảnh báo, nên không ghi đè được phần mặc định.

## Màn hình theo dõi và cài đặt team

Một lệnh duy nhất mở cả màn hình lẫn team:

```bash
./run-team.sh
```

Lệnh này mở trang http://127.0.0.1:8788 (cổng bận thì dùng cổng kế tiếp, địa chỉ in ra Terminal) và khởi động lead. Lead chào ở ô chat rồi **đứng chờ**. Bạn gõ việc vào ô nhập ở cuối khung Hoạt động (Enter để gửi) và xem teammate làm việc ngay trên trang. Xong việc lead báo kết quả và chờ việc tiếp. Thoát lead trong Terminal (Ctrl+C hoặc /exit) thì trang cũng tắt.

Muốn giao việc ngay từ lệnh: `./run-team.sh "Kênh nào hài lòng thấp nhất?"`. Chỉ mở trang cài đặt, không chạy team: `./run-team.sh ui`.

Kênh chat là một MCP server nhỏ (`monitor/chat.py`) cho lead công cụ `wait_for_message`, cộng một hook để việc gõ lúc lead đang bận cũng tới nơi. Tin nhắn nằm trong `.chat/` trên máy bạn, không gửi ra ngoài.

**Màn hình chính** (bố cục giống CCP): sơ đồ team bên trái, hội thoại và ô giao việc bên phải; nút "Cài đặt team" và "Kết quả" ở góc trên.
- Thẻ từng thành viên: đang làm gì (Đang làm, Nghỉ, Có thể đang chờ quyền, Chưa vào team), thao tác gần nhất, số thao tác.
- Dòng hoạt động: lead giao việc cho ai, ai nhắn ai, ai mở skill nào, đọc hay ghi file nào.
- Danh sách file trong `results/` (bấm để xem nội dung) và nhật ký cổng chất lượng.
- Chọn được lần chạy cũ ở ô chọn góc phải. Trang tự cập nhật mỗi 1,5 giây.
- Cách làm: đọc transcript mà Claude Code đã ghi sẵn trong `~/.claude/projects/`, chỉ đọc, không gửi gì ra ngoài. Việc bạn gõ ở ô chat đi theo kênh riêng nói ở trên. 

**Hộp Cài đặt team**: custom mà không sửa file tay.

| Phần | User làm được | Ghi vào |
|---|---|---|
| Bật/tắt theo thành viên | Tick/bỏ tick skill, công cụ, MCP cho từng thành viên. Có hiệu lực ngay, kể cả khi team đang chạy | `custom/overrides.json` |
| Rule | Viết thêm quy tắc cho cả team | `custom/rules.md` |
| Skill | Thêm, sửa, xóa skill | `custom/skills/` |
| Thành viên thêm | Thêm role: mô tả, khi nào lead giao việc, cách làm việc, chọn công cụ, MCP, skill | `custom/roles.json`, `custom/agents/`, `custom/team.md` |
| MCP server | Thêm hoặc xóa MCP server (tên, lệnh chạy, tham số). Teammate dùng được server này mà không phải duyệt từng lệnh | `custom/mcp.json`, rồi `.chat/team.settings.json` (tự sinh) |

Công tắc bật/tắt được thi hành bằng hook `.claude/hooks/team_guard.py`: khi một thành viên gọi thứ đã tắt, hook chặn và báo lý do. Lead không bị chặn.

Giới hạn có chủ ý, để custom không làm hỏng phần mặc định:
- Không sửa được agent, hook, quyền `deny` mặc định. Tên skill/role không được trùng bản mặc định.
- Dấu “–” trong bảng nghĩa là thành viên đó vốn không có thứ đó (ví dụ reviewer không có Write). Muốn thêm công cụ cho thành viên mặc định thì tạo thành viên thêm.
- Role thêm chọn trong 9 công cụ (Read, Grep, Glob, Write, Edit, Bash, WebSearch, WebFetch, SendMessage) cộng MCP server bạn đã thêm, và mặc định chỉ được ghi vào `results/`.
- MCP server bạn thêm sẽ chạy lệnh trên máy này khi team khởi động, nên chỉ thêm server bạn tin.
- Chia sẻ cho người khác: copy thư mục `custom/` sang máy họ.

## Cấu trúc

| Đường dẫn | Vai trò |
|---|---|
| `CLAUDE.md` | Rule chung của team |
| `.claude/agents/` | Thẻ từng role (tool, skill, mindset, Never) |
| `.claude/skills/` | `run-team` (quy trình của lead), `permission-test` |
| `.claude/team.settings.json` | Quyền (`allow` / `deny`) và hook mặc định, không sửa qua trang |
| `.chat/team.settings.json` | Tự sinh mỗi lần chạy: quyền ở trên cộng quyền dùng MCP server bạn đã thêm |
| `.claude/hooks/` | `log_tools.py` (ghi lệnh của ai), `check_deliverable.py` (cổng chất lượng, đọc file kết quả từ dòng `Deliver:` của từng thành viên) |
| `custom/` | Lớp project của user: `rules.md`, `skills/`, `agents/`, `team.md`, `overrides.json`, `mcp.json`. Mặc định trống |
| `custom-ui.py`, `monitor/`, `.chat/` (tự tạo) | Màn hình theo dõi và cài đặt team (`./run-team.sh ui`) |
| `custom-example/` | Skill và rule mẫu cho demo 3, bật bằng `./run-team.sh custom on` |
| `.claude/defaults.sha256` | Dấu vân tay các file mặc định, để `verify` biết có file nào bị sửa |
| `secret/`, `data/` | File mồi để thử `deny`, dữ liệu mẫu |
| `results/` | Kết quả mỗi lần chạy. Lần sau chạy, kết quả cũ chuyển sang `archive/` |

## Cấu trúc source

Toàn bộ source của khung nằm trong `team-demo/`. Thư mục gốc vừa là khung tạo team, vừa chứa bản demo ba role ở các mục trên.

```text
team-demo/
├── CLAUDE.md                  Rule của khung (thư mục này không phải một team)
├── README.md                  Tài liệu này
├── run-team.sh                Chạy demo gốc: check, test, verify, custom on/off, ui
├── custom-ui.py               Máy chủ web: màn hình theo dõi và hộp Cài đặt team
├── .claude/                   Cấu hình của demo gốc
│   ├── team.settings.json     Quyền allow/deny và hook mặc định
│   ├── agents/                Thẻ từng role
│   ├── skills/                run-team (quy trình của lead), permission-test
│   ├── hooks/                 log_tools.py, check_deliverable.py, team_guard.py
│   └── languages/             vi.md, ja.md, en.md
├── monitor/                   Công cụ dùng chung
│   ├── new_team.py            Tạo teams/<tên>/ từ core/
│   ├── make_team.py           Nạp role từ JSON vào team
│   ├── grants.py              Áp dụng overrides, sinh .chat/team.settings.json
│   ├── chat.py                MCP chat: wait_for_message và hook nhận tin
│   ├── events.py              Đọc transcript để dựng màn hình theo dõi
│   ├── ready.py               Hook giữ lệnh đầu cho tới khi MCP server kết nối xong
│   └── index.html             Giao diện web
├── core/                      Mẫu để sao chép khi tạo team mới
│   ├── run-team.sh, custom-ui.py, monitor/, CLAUDE.md
│   ├── .claude/               Quyền nền, hook, skill run-team, languages, defaults.sha256
│   └── custom/                Lớp project trống: rules.md, roles.json, overrides.json,
│                              mcp.json, team.md, skills/create-team
├── teams/                     Mỗi team một thư mục riêng, chạy độc lập
│   ├── dev-team/              Đội develop: 7 role, 23 skill, có src/ và tests/
│   ├── qa-team/
│   └── demo-team/
├── docs/                      framework-overview.md (giới thiệu khung)
├── archive/                   Kết quả cũ và file đã bỏ, không xóa hẳn
├── results/                   Kết quả của lần chạy hiện tại (không đưa vào git)
└── .chat/                     Hộp thư, tự tạo khi chạy (không đưa vào git)
```

Một thư mục team (ví dụ `teams/dev-team/`) có cùng khung với `core/`, cộng phần của riêng team:

| Đường dẫn | Vai trò |
|---|---|
| `custom/` | Lớp project của team: `rules.md`, `roles.json`, `agents/`, `skills/`, `mcp.json`, `overrides.json`, `team.md`. Đây là phần sửa được |
| `.claude/` | Phần mặc định, sinh từ `core/` và `custom/`. Không sửa tay; `defaults.sha256` để phát hiện file bị sửa |
| `src/`, `tests/`, `docs/` | Code và tài liệu mà team làm ra (chỉ team có quyền ghi) |
| `results/`, `archive/` | Kết quả lần chạy này và các lần trước |
| `data/`, `secret/` | Dữ liệu mẫu và file mồi để thử `deny` |

Luồng sinh file: `core/` → `new_team.py` → `teams/<tên>/` → `run-team.sh` gộp `custom/` vào `.claude/` → khởi động lead cùng trang web. Chi tiết xem `docs/framework-overview.md`.

## Nhiều team, mỗi team một thư mục

Mỗi team là một thư mục riêng và chạy trong session riêng, nên nhiều team có thể chạy cùng lúc.

```bash
python3 monitor/new_team.py <tên-team>   # tạo teams/<tên-team>/ từ thư mục core/
cd teams/<tên-team> && ./run-team.sh     # chạy team đó
```

Thư mục `core/` là phần lõi dùng chung: script, hook, quyền nền, `CLAUDE.md` chung và lớp project trống. Team mới chỉ sao chép `core/`, không đọc gì từ thư mục gốc hay từ team khác. Team đã tạo không bị ảnh hưởng khi sửa `core/`; muốn team mới có thay đổi thì tạo lại team.

Trong thư mục team, dùng `/create-team` để thêm role. Thư mục `teams/dev-team/` là đội develop: 7 role, 23 skill, quy trình trong `custom/rules.md`, và quyền ghi vào `src/`, `tests/`, `docs/`, cùng quyền git và gh cơ bản. Đội demo ở thư mục gốc không có các quyền này.

Mỗi team có hộp thư `.chat/`, thư mục `results/` và cổng trang Cài đặt team riêng. Trang của team thứ hai sẽ mở ở cổng kế tiếp, từ 8789.

## Lưu ý

- Agent Teams là tính năng thử nghiệm của Claude Code. Script tự bật bằng biến `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`.
- Mỗi lần chạy dùng hạn mức Subscription của bạn. Chạy team tốn nhiều hơn một phiên thường.
- Script bỏ qua `ANTHROPIC_API_KEY` nếu có trong môi trường, để không rơi sang API trả phí.
