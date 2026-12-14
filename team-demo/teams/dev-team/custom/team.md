# Thành viên thêm (lớp project)

Ngoài `researcher`, `writer` và `reviewer`, lead tạo thêm các teammate dưới đây khi điều kiện giao việc đúng. Tên và agent type của teammate là tên role.

- `ba`: Phân tích nghiệp vụ: làm rõ bài toán, viết đặc tả và tiêu chí chấp nhận. Giao khi: có yêu cầu nghiệp vụ mới hoặc có Change Request.
- `designer`: Thiết kế UX/UI: luồng, wireframe, trạng thái và thông số bàn giao cho dev. Giao khi: task có giao diện và ba đã có đặc tả.
- `devops`: Kỹ sư DevOps: mở pull request, xây dựng và triển khai, giữ kế hoạch quay lui và xử lý sự cố. Giao khi: task bắt đầu (mở PR nháp), khi qa đã ĐẠT (triển khai), hoặc có sự cố.
- `junior-developer`: Lập trình viên: làm việc nhỏ đúng tiêu chí, sửa lỗi đơn giản và tự kiểm thử trước khi bàn giao. Giao khi: senior-developer giao một task nhỏ có tiêu chí rõ.
- `process-improver`: Người cải thiện quy trình: đọc báo cáo và sổ lỗi, tìm xu hướng lặp lại, đề xuất thay đổi có bằng chứng và cách đo. Giao khi: cuối mỗi chu kỳ, hoặc khi log-recurring-error ghi lỗi lặp lại.
- `qa`: Kỹ sư kiểm thử: rà đặc tả, lập kế hoạch test theo rủi ro, báo lỗi và kết luận ĐẠT hoặc CHƯA ĐẠT. Giao khi: task có đặc tả, và sau khi dev báo xong.
- `senior-developer`: Lập trình viên cấp cao: thiết kế giải pháp, viết phần khó, review code và kèm cặp junior. Giao khi: có đặc tả đã Ready cần thiết kế kỹ thuật, hoặc có code cần review.
