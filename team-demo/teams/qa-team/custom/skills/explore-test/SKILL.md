---
name: explore-test
description: "Test thăm dò theo phiên có mục tiêu và thời gian, để tìm lỗi mà test case không bắt được. Dùng sau khi test case chạy xong."
---
# Test thăm dò (explore-test)

Ghi vào `docs/test-reports/<tính-năng>-explore.md`. Làm 5 bước:

1. Đặt hiến chương một câu: "Khám phá <khu vực> bằng <cách> để tìm <rủi ro>". Giới hạn 30 đến 60 phút.
2. Đi theo luồng người dùng thật, rồi phá: dữ liệu lạ, thao tác ngược thứ tự, bấm nhanh, mất kết nối giữa chừng.
3. Ghi vết liên tục: việc đã làm, điều thấy, nghi vấn.
4. Mỗi nghi vấn tái hiện lại một lần. Tái hiện được thì chuyển cho `bug-triager`.
5. Cuối phiên ghi: khu vực đã phủ, chưa phủ, số lỗi tìm được.

Quy tắc: chỉ ghi điều quan sát được. Không đoán nguyên nhân.
