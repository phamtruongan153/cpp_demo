---
name: verify-fix
description: "Kiểm tra lại lỗi đã sửa và hồi quy vùng liên quan. Dùng khi người viết code báo đã sửa một lỗi."
---
# Tái kiểm lỗi đã sửa (verify-fix)

Ghi vào `docs/test-reports/<lỗi>-verify.md`. Làm 5 bước:

1. Xác nhận build mới có chứa bản sửa (mã commit hoặc phiên bản).
2. Chạy lại đúng các bước tái hiện trong báo cáo lỗi, ghi kết quả thật.
3. Chạy hồi quy: các case P1 và các case cùng khu vực với lỗi.
4. Kết luận từng lỗi: `Đã sửa`, `Chưa sửa` hoặc `Sửa gây lỗi mới`. Chưa sửa hoặc lỗi mới thì trả lại kèm bằng chứng.
5. Cập nhật trạng thái lỗi. Chỉ đóng lỗi khi cả bước 2 và 3 đạt.

Quy tắc: không đóng lỗi chỉ vì người sửa nói đã xong.
