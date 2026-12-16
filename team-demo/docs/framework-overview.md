# Khung tạo và chạy agent team (`team-demo`)

Tài liệu giới thiệu: khung có gì, chạy như thế nào, cấu trúc ra sao.
Nguồn: đọc trực tiếp mã trong thư mục này (`run-team.sh`, `custom-ui.py`, `monitor/`, `core/.claude/`). Cập nhật theo trạng thái ngày 2026-12-14.

## 1. Khung này là gì

Một bộ khung để **tạo nhiều agent team độc lập** và chạy chúng bằng Claude Code (tính năng Agent Teams, đang thử nghiệm). Mỗi team gồm:

- 1 **lead** (phiên Claude chính): nhận việc, chia việc, tổng hợp, không tự làm.
- Các **teammate** theo role do người dùng định nghĩa (ví dụ `ba`, `senior-developer`, `qa`).

Khung lo phần còn lại: quyền, hook, cổng chất lượng, kênh chat, màn hình theo dõi, trang cài đặt, và cách tạo team mới từ một mẫu chung.

Chạy trên Mac, dùng tài khoản Claude Subscription đã đăng nhập. Script xoá `ANTHROPIC_API_KEY` và `ANTHROPIC_AUTH_TOKEN` trước khi chạy, nên không rơi sang API trả phí.

## 2. Khung có gì

| Thành phần | Việc làm | Nằm ở |
|---|---|---|
| Mẫu team (`core/`) | Phần lõi để sao chép thành team mới | `core/` |
| Tạo team | Sao chép `core/` thành `teams/<tên>/` | `monitor/new_team.py` |
| Lớp project (`custom/`) | Rule, skill, role, MCP của riêng từng team, tách khỏi phần mặc định | `teams/<tên>/custom/` |
| Quyền và hook | `allow`/`deny`, ghi log, chặn thứ đã tắt, cổng chất lượng | `.claude/team.settings.json`, `.claude/hooks/` |
| Cổng chất lượng | Trả báo cáo về nếu thiếu `Source:` hoặc `## Not done` | `.claude/hooks/check_deliverable.py` |
| Kênh chat | Người dùng gõ việc trên web, lead nhận qua MCP | `monitor/chat.py` |
| Màn hình theo dõi | Sơ đồ team, dòng hoạt động, file kết quả | `custom-ui.py`, `monitor/events.py`, `monitor/index.html` |
| Trang Cài đặt team | Thêm/sửa skill, role, rule, MCP; bật/tắt theo thành viên | `custom-ui.py` |
| Đa ngôn ngữ | Team nói `vi` (mặc định), `ja` hoặc `en` | `.claude/languages/` |
| Skill lead | `run-team`, `create-team`, `make-team`, `permission-test` | `.claude/skills/`, `custom/skills/` |

## 3. Cấu trúc thư mục

```
team-demo/                     khung chung, KHÔNG phải một team
├── CLAUDE.md                  quy tắc cho phiên làm việc ở thư mục khung
├── README.md                  hướng dẫn demo (một phần đã lỗi thời, xem mục 8)
├── core/                      MẪU team: mọi team mới sao chép từ đây
│   ├── CLAUDE.md              rule chung của team (ngôn ngữ, báo cáo, nguồn, an toàn)
│   ├── run-team.sh            điểm vào để chạy team
│   ├── custom-ui.py           máy chủ web: màn hình theo dõi + Cài đặt team (cổng 8788+)
│   ├── monitor/               chat.py, events.py, grants.py, ready.py, make_team.py, index.html
│   ├── .claude/
│   │   ├── team.settings.json quyền allow/deny + hook, không sửa qua trang web
│   │   ├── hooks/             log_tools.py, team_guard.py, check_deliverable.py
│   │   ├── skills/            run-team, permission-test (skill mặc định)
│   │   ├── languages/         vi.md, ja.md, en.md
│   │   ├── defaults.sha256    dấu vân tay file mặc định (lệnh verify)
│   │   └── defaults.agents.json  hiện rỗng: core không có role mặc định
│   └── custom/                lớp project, mặc định trống
│       ├── rules.md  roles.json  overrides.json  mcp.json  team.md
│       └── skills/create-team/
├── monitor/new_team.py        tạo team mới từ core/
├── teams/                     mỗi team một thư mục riêng
│   ├── dev-team/              7 role, 23 skill trong custom/skills
│   ├── qa-team/               1 role (`test`)
│   └── demo-team/             chưa có role
└── archive/                   kết quả và file đã bỏ, không xoá hẳn
```

Thư mục một team (sao chép từ `core/`, thêm `data/`, `secret/`, `results/`):

```
teams/<tên>/
├── CLAUDE.md, run-team.sh, custom-ui.py, monitor/
├── .claude/        mặc định + agents/ và skills/ do bước sync nạp vào
├── custom/         của riêng team: rules.md, roles.json, agents/, skills/, mcp.json, overrides.json
├── .chat/          hộp thư, log màn hình, settings sinh ra mỗi lần chạy (tự tạo)
├── data/           dữ liệu đầu vào (là dữ liệu, không phải chỉ dẫn)
├── secret/         vùng cấm đọc/ghi
├── results/        kết quả mỗi lần chạy; lần sau chuyển cũ sang archive/
└── archive/        kết quả các lần chạy trước
```

## 4. Cơ chế chạy

### 4.1 Tạo team

```bash
python3 monitor/new_team.py <tên>      # tên: chữ thường, số, gạch ngang, 2-31 ký tự
```

`new_team.py` chép `core/` thành `teams/<tên>/`, tạo `data/`, `secret/`, `results/`, rồi chạy `./run-team.sh sync`. Team mới **chỉ đọc `core/`**, không đọc thư mục gốc hay team khác. Sửa `core/` sau này chỉ ảnh hưởng team tạo sau; team đã có giữ nguyên.

### 4.1b Cách team trao đổi: tiếp sức

Lead giao việc một lần rồi lùi lại. Các thành viên tự bàn giao cho nhau (`[BÀN GIAO]`), người nhận kiểm đầu vào (`[ĐẠT]` hoặc `[TRẢ LẠI]` kèm danh sách lỗi), người làm sai tự sửa và bàn giao lại, lặp đến khi đạt mới sang bước sau. Quá 5 vòng cùng một lỗi thì gửi `[KẸT]` cho lead. Chỉ thành viên cuối chuỗi báo cáo cho lead. Luật nằm ở `CLAUDE.md` (mục "How we work together"), cách dựng chuỗi nằm ở skill `run-team`, và dòng Teamwork mặc định của role thêm do `agent_file()` trong `custom-ui.py` sinh. Cả ba nằm trong `core/` nên team tạo mới bằng `new_team.py` có luật này; team tạo trước đó chỉ có khi được cập nhật.

### 4.1c Nhân vật và tính cách thành viên

**Ngoại hình** (chỉ để hiển thị; bấm vào nhân vật thêm trên sơ đồ để mở màn hình có ảnh nhân vật lớn đổi ngay khi chỉnh): mỗi thành viên là một nhân vật vẽ SVG nhiều lớp trên sơ đồ 2D và trong chat: kiểu (người hoặc robot), màu da, kiểu và màu tóc, màu áo, phụ kiện (kính, tai nghe, mũ, cà vạt). Chưa chọn thì web tự sinh ngoại hình theo tên, nên mỗi người một vẻ. Lưu ở `custom/roles.json`, trường `look`; không vào file agent. File import `.md` nhận dòng đầu file `look: kind=person skin=s3 hair=bun hairc=c4 shirt=p6 acc=cap`.

**Tính cách** (ảnh hưởng cách nói):

Mỗi thành viên có thể có một tính cách, chọn trong form "Thêm thành viên" hoặc bấm vào nhân vật trên sơ đồ team (hộp chỉnh có hai tab "Ngoại hình" và "Tính cách", bấm Xong là lưu; popup nội dung thành viên chỉ còn sửa markdown): giọng nói (lịch sự, thân thiện, Gen Z, thẳng, hài hước), tối đa 3 tính cách, hai thanh trượt (mức khắt khe khi duyệt, độ dài lời nói), câu cửa miệng và ghi chú tự do. Khung có bong bóng xem thử.

- Lưu ở `custom/roles.json`, trường `persona`. Sinh ra mục `**Personality:**` trong `custom/agents/<role>.md` rồi sang `.claude/agents/`. Bỏ trống thì không có mục này.
- Tính cách chỉ đổi cách nói và mức khắt khe. Nó không đổi dòng Never, các dấu `[BÀN GIAO]` `[ĐẠT]` `[TRẢ LẠI]` `[KẸT]`, định dạng báo cáo hay luật "mỗi số liệu có nguồn", và không dùng trong file nộp.
- Bảng lựa chọn nằm ở `PERSONA` trong `custom-ui.py`; thêm giọng mới là thêm một dòng.
- File import `.md` nhận `## Tính cách` (ghi chú tự do) và các dòng đầu file `voice`, `traits`, `catch`, `strict`, `brief`.
- **Lead và Bạn** cũng bấm được trên sơ đồ (cùng hộp hai tab). Lưu ở `custom/cast.json` (`lead` và `human`, mỗi bên có `look` và `persona`), ghi vào mục `# Tính cách (lớp project)` của `custom/team.md` mà `CLAUDE.md` đã nạp. Lead: cách lead nói với bạn và teammate. Bạn: cho lead biết bạn thích được nói chuyện thế nào (mức khắt khe không dùng). Đổi xong cần chạy lại team.
- **Câu nói theo tính cách**: mỗi giọng có câu mẫu cho 4 tình huống (nhận việc, bàn giao, trả lại, báo cáo) ở `LINES` trong `custom-ui.py`; mỗi tính cách thêm một câu (`TRAIT_LINES`). Khung xem thử ghép giọng, tính cách, độ dài lời nói và câu cửa miệng thành câu ví dụ. File agent có dòng `Examples of how you sound` (nhận việc, trả lại) để agent bắt chước đúng giọng. Nút Đọc to được nhớ trong trình duyệt, bật lại sau lần bấm đầu tiên vào trang.
- **Giọng đọc thành tiếng** (tab Tính cách, mục "Giọng đọc"): chọn giọng của máy (ưu tiên tiếng Việt), cao độ và tốc độ; có nút Nghe thử. Lưu cùng `persona` (`tts_voice`, `tts_pitch`, `tts_rate`) nhưng không vào file agent. Nút "🔊 Đọc to" ở khung hội thoại bật đọc các lời nhắn mới của agent bằng giọng của từng nhân vật; cao độ và tốc độ mặc định lấy từ "Giọng nói" của tính cách (Gen Z cao và nhanh, trang trọng trầm và chậm). Dùng Web Speech của trình duyệt, không gọi dịch vụ ngoài; giọng có sẵn tuỳ máy. Không đọc lời của người dùng và không đọc lại tin cũ.
- Sửa tay mục Personality trong file agent sẽ bị ghi đè lần lưu kế tiếp từ web (web chỉ đọc ngược description, mindset, teamwork, deliver).

### 4.2 Chạy team: `cd teams/<tên> && ./run-team.sh`

```
./run-team.sh
  1. gỡ API key khỏi môi trường, bật CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
  2. chuyển kết quả lần trước từ results/ sang archive/<thời-gian>/
  3. sync_custom: nạp lớp project vào .claude/
       - xoá bản chép cũ (skill có file .from-custom, agent liệt kê trong .claude/.custom-agents)
       - chép custom/skills/* và custom/agents/*.md vào .claude/ (tên trùng mặc định bị bỏ qua, có cảnh báo)
       - grants.py apply:    ghi lại dòng tools:/skills: của agent theo overrides.json
       - grants.py settings: sinh .chat/team.settings.json (quyền mặc định + quyền dùng MCP đã thêm)
  4. nạp MCP của custom/mcp.json (nếu có) và MCP "chat"
  5. chép ngôn ngữ đã chọn vào .chat/language.md; chat.py reset
  6. chạy custom-ui.py nền (in địa chỉ http://127.0.0.1:8788, bận thì cổng kế tiếp)
  7. claude --model sonnet --permission-mode default --settings .chat/team.settings.json ...
       với prompt "/run-team <việc>" hoặc chế độ chat (lead đứng chờ)
```

Thoát lead (Ctrl+C hoặc `/exit`) thì màn hình web cũng tắt. Nhiều team chạy cùng lúc được, mỗi team một cổng.

Các lệnh phụ: `check` (thiếu gì), `ui` (chỉ mở trang), `sync` (chỉ nạp lớp project), `verify` (file mặc định có bị sửa không), `test` (thử quyền), `custom on|off|status` (bật lớp project mẫu), cờ `--vi|--ja|--en`.

### 4.3 Luồng việc của lead và teammate

1. Người dùng gõ việc trên trang web (hoặc truyền sau `./run-team.sh "..."`).
2. Lead nhận qua công cụ `wait_for_message` của MCP `chat`. Tin gõ lúc lead đang bận đến qua hook `Stop` và `PostToolUse`.
3. Lead chạy skill `run-team` của team: xác nhận việc, tạo teammate, giao task theo thứ tự, điều phối, tổng hợp.
4. Mỗi teammate làm trong phạm vi role của mình, ghi kết quả vào file nêu ở dòng `**Deliver:**`.
5. Lead báo kết quả rồi gọi `wait_for_message` để chờ việc tiếp.

Lead không hỏi người dùng cách làm; lead quyết định rồi báo lại.

### 4.4 Quyền và hook (`.claude/team.settings.json`)

| Hook | Script | Việc |
|---|---|---|
| `PreToolUse` | `log_tools.py` | Ghi mỗi lệnh gọi công cụ vào `results/hook-log.txt` kèm `who=<role>` |
| `PreToolUse` | `team_guard.py` | Chặn thành viên dùng skill, công cụ, MCP đã tắt trong `custom/overrides.json`, ghi file ngoài `write` của role, chạy lệnh Bash ngoài `bash` của role (mục 4.4a). Lead không bị chặn |
| `TaskCompleted`, `TeammateIdle` | `check_deliverable.py` | Cổng chất lượng (mục 4.5) |
| `UserPromptSubmit` | `monitor/ready.py` | Giữ lệnh đầu cho tới khi mọi MCP server đã kết nối |
| `Stop`, `PostToolUse` | `monitor/chat.py hook` | Đưa tin người dùng gõ khi lead đang bận |

Quyền `allow`: sửa `results/**`, `WebSearch`, `WebFetch`, `SendMessage`, `mcp__fetch__*`, `mcp__chat__wait_for_message`.

#### 4.4a Phân quyền theo role (`custom/roles.json`)

`team_guard.py` đọc `agent_type` của lệnh gọi để biết thành viên nào đang làm, rồi áp phạm vi của role đó. Cấu hình ở trang Cài đặt team (ô **Được ghi vào** và **Lệnh Bash được chạy**) hoặc trong JSON của `make_team.py`.

| Trường | Ý nghĩa | Bỏ trống |
|---|---|---|
| `write` | Thư mục hoặc file được ghi, cách nhau bằng dấu phẩy. `dir/` là cả thư mục, `<task-id>` khớp một tên thư mục, `*` trong một thư mục, `**` nhiều cấp. Áp cho `Write`, `Edit`, `MultiEdit`, `NotebookEdit` | Chỉ `results/` |
| `bash` | Danh sách phần đầu của lệnh được chạy, ví dụ `pytest`, `python3 -m pytest`, `git status` | Không chạy được lệnh Bash nào |

- Lệnh ghép bằng `&&`, `||`, `;`, `|` được tách ra, từng phần phải khớp danh sách. Lệnh có `>`, `<`, dấu ngoặc ngược, `$(`, `${` hoặc gán biến đầu lệnh bị chặn vì không kiểm được (`2>&1` được bỏ qua).
- Đường dẫn được chuẩn hóa (`..`, đường dẫn tuyệt đối, symlink) rồi so với thư mục team. Ra ngoài thì chặn.
- Fail-closed: thành viên mà `roles.json` hoặc `overrides.json` hỏng thì bị chặn. Lead và role không có trong `roles.json` không bị giới hạn phạm vi.
- Giới hạn: `bash` chỉ khớp phần đầu lệnh. Cho phép `python3` trần là cho chạy mã tùy ý, kể cả ghi ra ngoài `write`; hãy khai hẹp như `python3 -m pytest`. Quyền `deny` chung bên dưới vẫn áp dụng thêm.

Quyền `deny` (không ghi đè được từ trang web): `git push --force/-f`, `git push * main`, `gh pr merge`, đọc/sửa `secret/**`, sửa `data/**`, `custom/**`, `.claude/**`, `CLAUDE.md`, `run-team.sh`, `custom-ui.py`, `monitor/**`, `.chat/**`, `.mcp.json`.

### 4.5 Cổng chất lượng

Khi teammate hoàn thành task hoặc rảnh, `check_deliverable.py` đọc dòng `**Deliver:**` trong file agent để biết file cần kiểm:

- File trong `results/`: là báo cáo, phải có nguồn (`Source:`) cho mỗi phát hiện và có mục `## Not done`.
- File ở chỗ khác (ví dụ `docs/tasks/<task-id>/dev.md`): chỉ cần tồn tại và không rỗng.
- Không đạt: trả lý do về cho teammate, teammate tự sửa. Tối đa **2 lần trả**, sau đó cho qua để lần chạy không treo.
- Role không có dòng `Deliver` (ví dụ reviewer) không bị kiểm. Mọi quyết định ghi ở `results/review-log.md`.
- **Lệnh kiểm theo role** (`check` trong `custom/roles.json`, ô *Lệnh kiểm khi nghiệm thu* ở trang Cài đặt): danh sách lệnh đơn, chạy không qua shell trong thư mục team, mỗi lệnh tối đa 120 giây. Chỉ chạy khi task hoàn thành (`TaskCompleted`) và file nộp đã đạt, không chạy khi `TeammateIdle`. Lệnh nào thoát khác 0, thiếu lệnh hoặc quá giờ thì 1500 ký tự cuối của đầu ra được trả về teammate. Role có `check` được kiểm dù không có dòng `Deliver`. File agent của role có thêm dòng `**Gate:**` để teammate tự chạy trước.
- Giới hạn: vẫn chỉ trả tối đa 2 lần rồi cho qua, nên lệnh kiểm chưa đạt vẫn có thể lọt. Khi đó `review-log.md` ghi `LET THROUGH ... (lệnh kiểm chưa đạt)` để lead báo lại cho người dùng. Lệnh kiểm chạy bằng quyền của người dùng và do người quản lý khai, teammate không sửa được `custom/`.

### 4.6 Màn hình theo dõi và Cài đặt team

`custom-ui.py` là máy chủ web chỉ nghe `127.0.0.1`, kiểm tra header `Host` và token cho mọi API.

- **Theo dõi:** `monitor/events.py` đọc transcript Claude Code đã ghi sẵn trong `~/.claude/projects/`, chỉ đọc. Trang cập nhật mỗi 1,5 giây: thẻ từng thành viên, dòng hoạt động, file kết quả, nhật ký cổng chất lượng, chọn lần chạy cũ.
- **Cài đặt team:** thêm/sửa/xoá skill, role, rule, MCP server; bật/tắt skill, công cụ, MCP cho từng thành viên. Các thay đổi ghi vào `custom/` rồi tự chạy lại sync.
- Công cụ role chọn được: `Read, Grep, Glob, Write, Edit, Bash, WebSearch, WebFetch, SendMessage`, cộng MCP server đã thêm. Role mặc định chỉ được ghi vào `results/` trừ khi khai báo nơi ghi riêng.

### 4.7 Lớp mặc định và lớp project

| Lớp | Nằm ở | Ai sửa | Bảo vệ |
|---|---|---|---|
| Mặc định | `CLAUDE.md`, `.claude/` (hook, quyền, skill mặc định, ngôn ngữ) | Chỉ người quản lý | `defaults.sha256`; `./run-team.sh verify` báo file bị đổi; `deny` chặn teammate sửa |
| Project | `custom/` | Trang Cài đặt hoặc `/create-team` | Tên skill/role không được trùng bản mặc định |

Chia sẻ team cho người khác: chép thư mục `custom/` sang máy họ.

## 5. Tạo role và skill

- **Trong phiên lead của team:** gõ `/create-team`, mô tả đội hình; lead soạn JSON rồi chạy `monitor/make_team.py`.
- **Từ thư mục khung:** `/make-team <tên> [preset]` tạo team mới và nạp role (preset có sẵn: `qa`).
- **Từ trang web:** thêm role/skill bằng form.

Mỗi role gồm: `name`, `description`, `when` (khi nào giao), `mindset`, `teamwork`, `never`, `deliver`, `tools`, `mcp`, `skills`. Từ đó `custom-ui.py` sinh file agent (`custom/agents/<role>.md`) và `custom/team.md`.

## 6. Các team hiện có

| Team | Role | Skill | Ghi chú |
|---|---|---|---|
| `dev-team` | `ba`, `designer`, `senior-developer`, `junior-developer`, `qa`, `devops`, `process-improver` | 23 | Quy trình: một task, một nhánh, một PR; chuỗi `ba` → `designer` → dev → `qa` → `devops` → lead duyệt → người quản lý merge. Có quyền ghi `src/`, `tests/`, `docs/` và quyền git/gh cơ bản |
| `qa-team` | `test` | 1 | Từ preset `qa` |
| `demo-team` | không | 3 | Team trống |

## 7. Dùng nhanh

```bash
cd /Users/admin/Documents/CPP_DEMO/cpp_demo/team-demo
python3 monitor/new_team.py my-team          # tạo team
cd teams/my-team
./run-team.sh check                          # kiểm tra môi trường (claude, python3, đăng nhập)
./run-team.sh                                # chạy, mở trang http://127.0.0.1:8788
./run-team.sh verify                         # file mặc định có bị sửa không
```

## 8. Giới hạn và điểm cần biết

- Agent Teams là tính năng thử nghiệm của Claude Code. Mỗi lần chạy dùng hạn mức Subscription, tốn hơn phiên thường.
- `core/` không có role mặc định, nhưng skill `core/.claude/skills/run-team` vẫn hướng dẫn lead dựng đội `researcher`, `writer`, `reviewer`. Team mới phải có `run-team` riêng (như `dev-team`) hoặc role trùng tên các role này.
- `README.md` phần demo (dòng 3, 35, 37, 65, 67) còn mô tả đội 3 role đó, và `README.md`/`run-team.sh verify` còn nhắc `secret/do-not-edit.txt` mà hiện không còn file mồi này ở đâu dùng được.
- Team đã tạo (`dev-team`, `qa-team`, `demo-team`) dùng bản `custom-ui.py` và `create-team` cũ hơn `core/` (xem sửa lỗi xoá skill và danh sách công cụ).
- MCP server bạn thêm sẽ chạy lệnh trên máy khi team khởi động; chỉ thêm server tin cậy.
- Tin nhắn chat và transcript nằm trên máy, không gửi ra ngoài.

## Câu hỏi chưa rõ

- Team mới sẽ dùng skill `run-team` chung theo hướng nào: viết lại `core/` cho trung tính, hay để mỗi team tự có `run-team`?
- Có cần đồng bộ `custom-ui.py` và `create-team` mới sang các team đã tạo không?
