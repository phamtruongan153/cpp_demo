---
name: write-test-cases
description: "Viết test case chi tiết từ AC và kế hoạch test: bước, dữ liệu, kết quả mong đợi, truy vết về AC. Dùng sau khi kế hoạch test đã chốt."
---
# Viết test case (write-test-cases)

Ghi vào `docs/qa/<tính-năng>-test-cases.md`. Làm 6 bước:

1. Lấy từng AC trong kế hoạch test, mỗi AC có ít nhất một case.
2. Mỗi case có: mã `TC-<tính-năng>-<số>`, AC liên quan, tiền điều kiện, các bước, dữ liệu, kết quả mong đợi.
3. Thêm case âm (dữ liệu sai, thiếu quyền, bấm hai lần) và case biên (rỗng, dài tối đa, số 0, số âm).
4. Mỗi bước chỉ làm một việc, kết quả mong đợi quan sát được, không viết "hoạt động đúng".
5. Gắn nhãn: `P1`/`P2`/`P3`, `thủ công` hoặc `tự động`.
6. Kiểm tra bảng truy vết: không AC nào thiếu case, không case nào không có AC.

Quy tắc: dữ liệu test lấy từ file hoặc tự tạo, không dùng dữ liệu thật của người dùng.
