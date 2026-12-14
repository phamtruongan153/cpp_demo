---
name: write-requirements
description: Viết đặc tả nghiệp vụ gồm user story, tiêu chí chấp nhận, luồng và phạm vi, để dev, QA và designer làm theo. Dùng khi có yêu cầu nghiệp vụ mới.
---
# Viết đặc tả (write-requirements)

Ghi vào `docs/requirements/<tính-năng>.md`. Làm đủ 7 bước theo thứ tự:

1. **Bài toán:** mô tả vấn đề, không nêu giải pháp.
2. **Tác nhân và mục tiêu:** ai dùng, họ cần đạt gì.
3. **User story:** dạng "Là <người>, tôi muốn <việc>, để <lợi ích>".
4. **Luồng:** luồng chính và luồng thay thế.
5. **Tiêu chí chấp nhận (AC):** mỗi story có AC dạng Given/When/Then, kiểm thử được.
6. **Ngoài phạm vi:** liệt kê rõ những gì không làm.
7. **Câu hỏi còn mở:** mỗi câu hỏi có người trả lời.

Trước khi lưu, tự kiểm tra:
- Mỗi story có ít nhất một AC.
- Mỗi AC kiểm thử được bằng một hành động và một kết quả quan sát được.
- Không có tên công nghệ hay kiến trúc.
- Mục nào không điền được thì ghi `Missing` kèm câu hỏi, không để trống.

Cuối file có dòng trạng thái: `Trạng thái: Draft`, rồi đổi sang Ready khi đã được review.

Chuyển giao: màn hình gửi `designer`; ràng buộc kỹ thuật gửi `senior-developer`; AC gửi `qa` để kiểm tra khả năng kiểm thử.
