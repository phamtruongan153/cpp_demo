---
name: review-requirements
description: Kiểm tra đặc tả trước khi các agent khác bắt đầu làm. Ra kết luận PASS hoặc REVISE, không tự sửa đặc tả.
---
# Kiểm tra đặc tả (review-requirements)

Ghi vào `docs/requirements/<tính-năng>-review.md`. Làm 8 bước:

1. Đọc toàn bộ đặc tả.
2. Kiểm tra đầy đủ: có đủ mục bắt buộc không.
3. Truy vết: mỗi story nối được tới AC và luồng.
4. Khả năng kiểm thử: mỗi AC kiểm thử được không.
5. Phạm vi: có mục nào ngoài phạm vi đã ghi không.
6. Nhất quán: các mục có mâu thuẫn nhau không.
7. Câu hỏi mở: liệt kê và đếm.
8. Kết luận: PASS hoặc REVISE.

Mỗi phát hiện là một mục `### <mức>: <tóm tắt>` với mức `Blocking`, `Major` hoặc `Minor`, có dòng `Source:` trỏ tới mục trong đặc tả, và có người chịu trách nhiệm sửa. Cuối file có `## Not done`.

Skill này không sửa đặc tả trong lúc kiểm tra.

Chuyển giao: lỗi kỹ thuật gửi `senior-developer`; lỗi màn hình gửi `designer`; câu hỏi nghiệp vụ gửi lead để chuyển người quản lý hoặc khách hàng.
