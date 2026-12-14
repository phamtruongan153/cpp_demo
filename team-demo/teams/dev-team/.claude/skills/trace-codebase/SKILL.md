---
name: trace-codebase
description: Đọc code có sẵn trước khi sửa: tìm điểm vào, luồng dữ liệu, nơi gọi và tính năng bị ảnh hưởng. Dùng trước khi sửa một hàm hay module.
---
# Lần theo code (trace-codebase)

Ghi ghi chú luồng vào `docs/tasks/<task-id>/dev.md`. Làm 6 bước:

1. Tìm điểm vào của chức năng.
2. Theo luồng dữ liệu từ điểm vào tới nơi lưu.
3. Tìm mọi nơi gọi hàm sẽ sửa.
4. Đọc test hiện có để biết hành vi đang được kỳ vọng.
5. Đánh giá tính năng khác bị ảnh hưởng. Nếu vượt task thì báo `senior-developer`.
6. Ghi ranh giới: các file được phép sửa trong task.

Mỗi khẳng định về code phải có dòng `Source:` là file và dòng.
