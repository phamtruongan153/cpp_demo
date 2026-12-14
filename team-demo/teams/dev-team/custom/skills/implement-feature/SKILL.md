---
name: implement-feature
description: Triển khai một task đã có trong kế hoạch theo kiểu viết test trước, code tối thiểu, tự kiểm diff và commit theo conventional commit. Dùng khi nhận một task cụ thể.
---
# Triển khai một task (implement-feature)

Làm 7 bước:

1. Xác nhận task có trong `docs/technical/` và có AC.
2. Viết test cho từng AC, cả trường hợp thành công và thất bại. Chạy test và xác nhận test thất bại đúng lý do.
3. Viết code tối thiểu để test đạt.
4. Chạy test liên quan, rồi chạy bộ test của module.
5. Tự kiểm diff: không log gỡ lỗi, không bí mật, không sửa ngoài phạm vi task.
6. Cập nhật tài liệu nếu hành vi người dùng đổi.
7. Commit theo conventional commit, rồi gửi `review-code` và báo `qa`.

Quy tắc:
- Tên test mô tả hành vi, không chứa mã task.
- Không merge trước khi được review.
- Không sửa test để qua.
