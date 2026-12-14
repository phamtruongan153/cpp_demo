---
name: release-check
description: Kiểm tra sáu cổng trước phát hành và kết luận ĐẠT hoặc CHƯA ĐẠT. Dùng trước khi triển khai production.
---
# Kiểm tra phát hành (release-check)

Ghi vào `docs/qa/<tính-năng>-release.md`. Kiểm tra 6 cổng:

1. Build khớp với build `devops` đã xác nhận.
2. Mọi P1 đã chạy trên build này.
3. Không còn lỗi `Critical` hoặc `Major` đang mở.
4. Mọi AC có kết quả.
5. Hồi quy đạt.
6. UAT đã được khách hàng hoặc `ba` xác nhận, và kế hoạch quay lui đã được `devops` xác nhận.

Kết luận ĐẠT khi cả sáu cổng đạt. Nếu không, kết luận CHƯA ĐẠT kèm số cổng không đạt.

QA không tự phê duyệt ngoại lệ. Sau triển khai, chạy smoke test P1 trong 30 phút đầu.
