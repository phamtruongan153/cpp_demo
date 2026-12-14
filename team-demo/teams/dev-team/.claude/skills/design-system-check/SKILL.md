---
name: design-system-check
description: Đối chiếu các thành phần giao diện với design system để tái sử dụng component, tránh tạo component trùng lặp. Dùng trước khi chốt thiết kế.
---
# Kiểm tra design system (design-system-check)

Registry nằm ở `docs/design/design-system.md`. Làm 5 bước:

1. Kiểm kê thành phần trên mỗi màn hình.
2. Đối chiếu với registry. Mỗi thành phần có một trong ba kết quả: dùng lại, biến thể, hoặc mới.
3. Giá trị màu, chữ, khoảng cách phải lấy từ token. Không ghi giá trị cứng.
4. Component mới chỉ thêm khi không có phương án có sẵn, và được dùng từ hai nơi trở lên hoặc là phần cốt lõi.
5. Thay đổi component dùng chung: liệt kê các tính năng bị ảnh hưởng, và tăng phiên bản theo mức bản vá, thứ yếu hoặc lớn.

Cập nhật registry với tên và phiên bản của component mới hoặc đã đổi.

Chuyển giao: thay đổi lớn gửi `senior-developer` và `junior-developer` trước khi chốt.
