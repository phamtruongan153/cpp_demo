---
name: handle-incident
description: Xử lý sự cố sau triển khai hoặc trên production: phân loại, giảm thiểu trước, thu thập bằng chứng, khoanh vùng và viết báo cáo sau sự cố. Dùng khi có sự cố.
---
# Xử lý sự cố (handle-incident)

Ghi nhật ký vào `docs/deploy/incidents/`. Làm 7 bước:

1. Xác nhận phạm vi và thời điểm.
2. Phân loại `Sev1`, `Sev2` hoặc `Sev3` và thông báo tương ứng.
3. Giảm thiểu trước. Nếu sự cố trùng với lần triển khai gần đây thì quay lui ngay theo `rollback-plan`.
4. Thu thập bằng chứng: log, số liệu, thời điểm.
5. Khoanh vùng cùng `senior-developer`. Không sửa code trong lúc sự cố.
6. Xác nhận khôi phục trong 30 phút. `qa` chạy smoke test.
7. Viết báo cáo sau sự cố trong 5 ngày làm việc: dòng thời gian, nguyên nhân gốc, việc cần làm kèm người nhận.

Không quy trách nhiệm cá nhân. Báo cáo tập trung vào quy trình và hệ thống.
