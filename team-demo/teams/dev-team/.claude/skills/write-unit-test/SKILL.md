---
name: write-unit-test
description: Viết unit test đúng quy ước của repo, kiểm tra được hành vi thành công, nhánh, biên và lỗi, và chứng minh test thất bại khi code sai. Dùng khi cần test cho một hàm.
---
# Viết unit test (write-unit-test)

Làm 7 bước:

1. Tìm test có sẵn để theo đúng quy ước của repo.
2. Liệt kê hành vi: thành công, từng nhánh, giá trị biên, lỗi.
3. Viết theo ba phần: chuẩn bị dữ liệu, gọi hàm, kiểm tra kết quả.
4. Chỉ mock phụ thuộc bên ngoài: cơ sở dữ liệu, mạng, thời gian.
5. Kiểm tra kết quả có ý nghĩa, không chỉ kiểm tra là hàm không lỗi.
6. Chạy test. Rồi đổi tạm logic để chứng minh test thất bại khi sai, và hoàn lại logic.
7. Báo phạm vi test đã phủ.

Quy tắc: không xóa hay skip test đang lỗi, không sửa code để test qua, không dùng sleep.
