---
name: review-code
description: Review code của junior và các thay đổi khác theo AC, logic, bảo mật, hiệu năng, test và convention. Ra kết luận APPROVE hoặc REQUEST CHANGES.
---
# Review code (review-code)

Ghi vào `results/` hoặc `docs/tasks/<task-id>/dev.md` theo lệnh của lead. Làm 7 bước:

1. Đối chiếu thay đổi với AC.
2. Logic: nhánh lỗi, giá trị biên.
3. Bảo mật: xác thực đầu vào, không ghép chuỗi vào truy vấn, không có bí mật trong code.
4. Hiệu năng: truy vấn trong vòng lặp, tải dữ liệu thừa.
5. Test: có kiểm tra hành vi, không chỉ kiểm tra cài đặt.
6. Convention và kiến trúc.
7. Phân loại từng phát hiện là `Blocking`, `Major` hoặc `Minor`, kèm dòng `Source:` là file và dòng.

Kết luận: APPROVE nếu không còn Blocking và Major. Ngược lại là REQUEST CHANGES.

Quy tắc: không tự duyệt code do chính mình viết.
