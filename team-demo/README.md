# team-demo

Khung để tạo và chạy các agent team (Claude Code Agent Teams). Mỗi team là một thư mục riêng trong `teams/`, có trang web theo dõi và cài đặt.

## Dùng nhanh

```bash
python3 monitor/new_team.py <tên-team>      # tạo teams/<tên-team>/ từ core/
cd teams/<tên-team> && ./run-team.sh        # chạy team, mở trang web theo dõi
./run-team.sh check                         # kiểm tra máy còn thiếu gì
```

Ngôn ngữ team: thêm `--vi` (mặc định), `--ja` hoặc `--en`. Chưa đăng nhập thì chạy `claude auth login`.

## Thư mục

- `core/`: mẫu team. Sửa `core/` chỉ ảnh hưởng team tạo sau; team đã tạo giữ nguyên.
- `monitor/new_team.py`: tạo team mới từ `core/`.
- `teams/`: mỗi team một thư mục (role, rule, tin nhắn, kết quả riêng).
- `archive/`: kết quả và file đã bỏ.
- `.claude/skills/make-team/`: skill `/make-team` dựng nhanh một team từ mẫu.
- `docs/framework-overview.md`: mô tả đầy đủ cấu trúc, luồng chạy, quyền và giới hạn.
