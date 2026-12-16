---
name: report-bug
description: "Báo lỗi đủ để lập trình viên tái hiện và sửa, tách mức độ nghiêm trọng và mức độ ưu tiên, kiểm tra trùng lặp. Dùng khi tìm thấy lỗi."
---
# Báo lỗi (report-bug)

Làm 7 bước:

1. Tái hiện hai lần trên trạng thái sạch.
2. Rút gọn các bước tái hiện.
3. Ghi mong đợi (lấy từ AC) và thực tế (chỉ ghi điều quan sát được).
4. Đính kèm bằng chứng: ảnh chụp, log, dữ liệu.
5. Chấm hai trường riêng: mức độ nghiêm trọng (`Critical`, `Major`, `Minor`, `Trivial`) và mức độ ưu tiên (`P1`, `P2`, `P3`).
6. Kiểm tra trùng lặp với lỗi đã có.
7. Gửi cho đúng người viết code (hoặc lead nếu không rõ). Khi có bản sửa thì dùng `verify-fix`.

Quy tắc: không hạ mức độ để bản phát hành qua. Mức ưu tiên do người quản lý quyết định và được ghi lại.
