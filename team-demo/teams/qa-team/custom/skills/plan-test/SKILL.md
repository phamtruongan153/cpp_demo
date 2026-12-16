---
name: plan-test
description: "Lập kế hoạch test theo rủi ro, truy vết được về AC, có tiêu chí vào và ra. Dùng khi build đã sẵn sàng để kiểm thử."
---
# Kế hoạch test (plan-test)

Ghi vào `docs/qa/<tính-năng>-test-plan.md`. Làm 7 bước:

1. Xác định phạm vi và phần ngoài phạm vi.
2. Chấm rủi ro từng AC theo ảnh hưởng và khả năng xảy ra, chia P1, P2, P3.
3. Chọn loại test cho từng AC.
4. Viết test case mã `TC-<tính-năng>-<số>`, mỗi case truy vết về AC.
5. Ước lượng thời gian theo khoảng. Chọn test cho từng đợt phát hành. Phần bị bỏ phải ghi rõ.
6. Quyết định tự động hóa cho luồng P1 lặp lại.
7. Ghi môi trường và dữ liệu test.

Cổng: vào khi người chạy test đã xác nhận build và đặc tả đã chốt. Ra khi các P1 đã chạy và không còn lỗi `Critical` hoặc `Major` đang mở.
