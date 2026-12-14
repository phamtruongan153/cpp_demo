---
name: deploy-checklist
description: "Thực hiện triển khai production an toàn: kiểm tra kết luận QA, đối chiếu artifact, cấu hình, migration, quét bảo mật và kế hoạch quay lui, rồi xác nhận sau triển khai. Dùng khi QA đã ĐẠT."
---
# Checklist triển khai (deploy-checklist)

Ghi vào `docs/deploy/<ngày>-<phiên-bản>.md`. Làm 9 bước:

1. Kết luận QA phải là ĐẠT.
2. Artifact phải cùng digest với artifact đã test. Không build lại.
3. Cấu hình và bí mật không nằm trong repo.
4. Migration: thứ tự đã được `senior-developer` xác nhận, có sao lưu nếu có rủi ro.
5. Kết quả quét bảo mật không có lỗi chưa có ngoại lệ được duyệt.
6. Kế hoạch quay lui đã tồn tại.
7. Thông báo cho các bên liên quan.
8. Triển khai dần nếu hạ tầng hỗ trợ.
9. Xác nhận trong 30 phút: smoke test, tỷ lệ lỗi, độ trễ, log.

Điều kiện dừng: QA chưa ĐẠT, artifact không khớp, thiếu kế hoạch quay lui, hoặc bước quét bảo mật lỗi chưa có ngoại lệ.
