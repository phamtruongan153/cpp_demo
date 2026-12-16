---
name: write-automated-test
description: "Viết và chạy test tự động cho các case P1 lặp lại, ổn định, độc lập nhau. Dùng sau khi có test case được gắn nhãn tự động."
---
# Test tự động (write-automated-test)

Ghi vào `tests/`. Làm 6 bước:

1. Chọn các case gắn nhãn `tự động` trong `docs/qa/<tính-năng>-test-cases.md`.
2. Dùng khung test có sẵn của dự án, không thêm thư viện mới khi chưa cần.
3. Mỗi test độc lập: tự tạo dữ liệu, tự dọn, không phụ thuộc thứ tự chạy.
4. Tên test chứa mã `TC-...`, để truy vết về case.
5. Chạy ba lần liên tiếp. Test lúc đỏ lúc xanh là test lỗi, sửa trước khi bàn giao.
6. Ghi lệnh chạy và kết quả thật (số đạt, số lỗi) vào `docs/test-reports/<tính-năng>-auto.md`.

Quy tắc: không sửa code sản phẩm để test qua. Không xóa hoặc bỏ qua test đang lỗi.
