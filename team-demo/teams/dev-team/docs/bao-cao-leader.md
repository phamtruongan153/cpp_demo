# Báo cáo tiến độ: khung team và dev-team

Ngày: 2026-12-14

## TL;DR
Khung team đã tách lớp rõ ràng và sửa các lỗi chặn chạy. Dev-team đã chạy được một task (DEV-001) qua hai bước đầu của chuỗi, và cổng chất lượng hoạt động. Còn ba quyết định đang chờ anh/chị: cấp quyền cho teammate, giữ hay khôi phục `ba.md`, và cách tách nhánh cho nhiều task.

## 1. Đã làm xong
- **Tách khung và team.** `core/` là bản mẫu chung. Mỗi team là một thư mục riêng dưới `teams/`. Đội demo đã chuyển vào `teams/demo-team/`. Lớp `custom/` ở gốc đã chuyển vào `archive/`, không xóa.
- **Skill tạo team.** Có `make-team` (nạp role từ preset hoặc mô tả) và `create-team` (chạy trong phiên lead của team).
- **Sửa lỗi giao diện gốc.** `custom-ui.py` không còn crash khi thiếu manifest. Đã đồng bộ vào `core/`.
- **Cổng chất lượng (`check_deliverable.py`) viết lại.** Trước đây cổng bỏ qua dev-team vì chỉ nhìn `results/`. Bản mới đọc dòng `**Deliver:**` của từng role, kiểm file ở `docs/`, `plans/` và `results/`. Đã test 8 tình huống, kết quả đúng.
- **Skill `run-team` của dev-team.** Trước đây là skill của đội demo. Viết lại thành chuỗi: ba, designer (nếu có UI), senior, junior, senior review, qa, devops. Lead chỉ duyệt, không tự merge.
- **Dọn qa-team.** Bỏ role `phan-test` lỗi (đã lưu vào `archive/`), còn role `test`.

## 2. Trạng thái dev-team (DEV-001: safe_divide)
| Bước | Kết quả | Ghi chú |
|---|---|---|
| ba | Đã viết `docs/tasks/DEV-001/ba.md`, cổng PASSED lúc 15:08 | File này đang khác bản trong git |
| senior-developer | Đã viết `docs/tasks/DEV-001/dev.md`, cổng PASSED lúc 15:18 | Kết luận: code hiện có đã đạt AC-1 đến AC-8, không cần code mới. Chưa tự kiểm lại. |
| junior, senior review, qa, devops | Chưa chạy | Lead đang điều phối |

Tiến trình vẫn đang chạy (PID 52849 và 53005). `src/` và `tests/` chưa thay đổi. Chưa commit gì.

## 3. Quyết định đang chờ
1. **Quyền cho teammate.** Teammate bị chặn khi chạy lệnh test và `git status`. Đề xuất A: cho phép hẹp, gồm `python3 -m unittest`, `pytest`, `git status/diff/log`, `ls`, `grep`, `head`, `wc`, vẫn giữ danh sách cấm. Có hiệu lực sau khi team khởi động lại.
2. **`DEV-001/ba.md`.** Giữ bản mới (đã sửa) hay khôi phục bản git.
3. **Nhiều task song song.** Luật hiện tại là "một task, một nhánh `feat/<task-id>-<slug>`". Nhưng các team đang dùng chung một thư mục làm việc, nên đổi nhánh sẽ ảnh hưởng tất cả. Cần chọn: mỗi team một worktree riêng (đề xuất, đã phân tích), hay một team chạy một lúc.
4. **Cổng cố định theo team.** Hiện mọi team dùng chung cổng 8788. Đề xuất cổng cố định theo tên team và tiêu đề trang có tên team. Chưa làm.

## 4. Vấn đề còn lại (chưa sửa)
- Quyết định khi gặp câu hỏi đặc tả chưa rõ (DEV-001 mục 4): có cần test khóa `b=-0.0`, `b=False` không; `nan` hành xử thế nào; đầu vào không phải số có nên ghi docstring không.
- `senior-developer` và `junior-developer` đều ghi vào `dev.md`. Skill đã yêu cầu viết nối tiếp, nhưng agent file chưa sửa.
- Luật `rules.md` nói devops chạy cuối, còn `team.md` nói devops mở PR nháp đầu task. Skill đang theo `rules.md`.
- Cổng chất lượng chưa kiểm định dạng file dev-team (`## Not done`, `Source:`), chỉ kiểm có tồn tại và không rỗng.
- Gốc `verify` và `grants.py check` vẫn lỗi vì thiếu manifest cũ. Chưa khôi phục.
- Còn vài mục dọn dẹp: lệnh `custom on|off` trỏ đến `custom-example/` đã mất, tiêu đề "Demo team" trong `index.html`, README có vài dòng cũ.

## 5. Đề xuất bước tiếp
1. Chốt quyết định 1 và 2 để chạy lại DEV-001 cho đến qa.
2. Chốt cách tách nhánh (quyết định 3) trước khi chạy nhiều task.
3. Sau đó làm cổng cố định (quyết định 4) và dọn các mục ở mục 4.

## Câu hỏi còn mở
- Có cần test khóa các hành vi ngoài phạm vi của `safe_divide` không (Q-A trong `dev.md`)?
- Kết luận "không cần code mới" của senior đã được kiểm lại chưa? Hiện chưa, cần chạy `python3 -m unittest tests.test_calc` để xác nhận.
