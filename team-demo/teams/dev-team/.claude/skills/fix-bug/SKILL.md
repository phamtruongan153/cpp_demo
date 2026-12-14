---
name: fix-bug
description: Sửa lỗi đơn giản trong phạm vi code của task, bằng cách tái hiện lỗi, tìm nguyên nhân gốc và viết test thất bại trước. Dùng khi có lỗi được giao.
---
# Sửa lỗi (fix-bug)

Làm 9 bước:

1. Tái hiện lỗi. Nếu không tái hiện được thì hỏi `qa`.
2. Đọc log, tìm lỗi đầu tiên theo thời gian.
3. Khoanh vùng bằng `trace-codebase`.
4. Viết một câu giả thuyết nguyên nhân gốc và kiểm chứng.
5. Kiểm tra phạm vi. Nếu nằm ở module chung hoặc kiến trúc thì chuyển cho `senior-developer`.
6. Viết test thất bại trước, bằng `write-unit-test`.
7. Sửa nguyên nhân gốc, tối thiểu.
8. Chạy lại các bước tái hiện.
9. Xóa log tạm, rồi báo cáo.

Quy tắc: không bắt lỗi rồi nuốt đi, không dùng retry hay sleep để che lỗi, không tắt test.
