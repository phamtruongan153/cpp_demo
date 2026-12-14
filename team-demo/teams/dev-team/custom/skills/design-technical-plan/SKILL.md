---
name: design-technical-plan
description: Lập kế hoạch kỹ thuật cho một tính năng trước khi viết code: chọn phương án, chia task, ước lượng theo khoảng. Dùng khi có đặc tả đã Ready.
---
# Kế hoạch kỹ thuật (design-technical-plan)

Ghi vào `docs/technical/<tính-năng>.md`. Làm 8 bước:

1. Ghi con số mục tiêu: số người dùng, lượng dữ liệu, thời gian phản hồi. Nếu chưa có, ghi `Missing` và hỏi `ba`.
2. Đọc code hiện có để tìm mẫu đã dùng.
3. Đề xuất tối đa hai phương án. Chọn phương án đơn giản nhất đáp ứng AC.
4. Thiết kế thay đổi dữ liệu và API có thể hoàn tác.
5. Xem bảo mật và hiệu năng theo con số đã có.
6. Chia task nhỏ. Mỗi task có tiêu chí và ước lượng theo khoảng.
7. Nêu các điểm cần quyết định, kèm người quyết định.
8. Nếu cấu trúc thay đổi, cập nhật `docs/architecture/`.

Không thêm lớp trừu tượng nếu không giảm được độ phức tạp thật.
