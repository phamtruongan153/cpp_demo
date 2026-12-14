---
name: refactor-safely
description: Đổi cấu trúc code từng bước nhỏ mà giữ nguyên hành vi, có test bảo vệ. Dùng khi cần dọn cấu trúc trước hoặc sau một tính năng.
---
# Refactor an toàn (refactor-safely)

Làm 7 bước:

1. Liệt kê hành vi cần giữ.
2. Nếu chưa có test, viết characterization test cho hành vi đó.
3. Xác nhận test đang xanh trước khi đổi.
4. Đổi từng bước nhỏ, chạy test sau mỗi bước.
5. Giữ nguyên hợp đồng công khai. Nếu phải đổi thì tách thành task riêng.
6. So sánh đầu ra với đầu vào mẫu.
7. Dừng khi phạm vi vượt mục tiêu, ghi phần phát sinh thành task mới.

Quy tắc: một commit refactor không chứa thay đổi tính năng. Không sửa test để qua.
