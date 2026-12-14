---
name: design-flow
description: Vẽ luồng người dùng, wireframe và các trạng thái của màn hình, rồi đi thử luồng đối chiếu với tiêu chí chấp nhận trước khi vẽ chi tiết. Dùng khi có tính năng có giao diện.
---
# Vẽ luồng và wireframe (design-flow)

Ghi vào `docs/design/<tính-năng>.md`. Làm 9 bước:

1. Đọc yêu cầu và AC trong `docs/requirements/`.
2. Vẽ luồng chính với số bước ít nhất.
3. Đánh mã màn hình S1, S2... và gắn mỗi màn hình với AC.
4. Vẽ wireframe bằng văn bản hoặc ASCII.
5. Ghi trạng thái của mỗi màn hình: trống, đang tải, lỗi, thành công, không có quyền.
6. Ghi luồng lỗi và đường thoát.
7. Đi thử luồng: đi từng bước và đối chiếu với AC. Ghi bước nào không khớp.
8. Ghi khả năng truy cập ở mức luồng: thứ tự focus, hành động chính.
9. Chuyển giao cho `senior-developer` nếu có ràng buộc kỹ thuật.

Quy tắc: mỗi màn hình chỉ có một hành động chính.

Giới hạn: wireframe là văn bản. Không tạo prototype bấm được nếu chưa có công cụ thiết kế.
