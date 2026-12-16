---
name: review-test-basis
description: "Rà đặc tả để tìm trường hợp biên, chỗ mơ hồ và AC không kiểm thử được, trước khi viết test. Dùng khi đặc tả mới được chuyển sang QA."
---
# Rà đặc tả cho test (review-test-basis)

Ghi vào `docs/qa/<tính-năng>-test-basis.md`. Làm 6 bước:

1. Đọc luồng như người dùng sẽ làm sai: thiếu dữ liệu, bấm hai lần, mất mạng, thiếu quyền.
2. Kiểm tra từng AC có kiểm thử được không.
3. Tìm trường hợp biên thực tế.
4. Đối chiếu với mục Change history của đặc tả.
5. Gửi phát hiện cho `test-analyst` (người giữ đặc tả) hoặc lead kèm câu hỏi cụ thể, phân loại `Blocking`, `Major` hoặc `Minor`.
6. Đánh dấu phần đang chờ để không viết test cho phần đó.

Mỗi phát hiện có dòng `Source:` là mục trong đặc tả.
