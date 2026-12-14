---
name: rollback-plan
description: Lập kế hoạch quay lui trước khi phát hành: ngưỡng kích hoạt đo được, cách hoàn tác từng thành phần, tương thích dữ liệu và diễn tập. Dùng trước mỗi lần phát hành.
---
# Kế hoạch quay lui (rollback-plan)

Ghi vào `docs/deploy/<tính-năng>-rollback.md`. Làm 7 bước:

1. Đặt ngưỡng kích hoạt đo được: tỷ lệ lỗi, độ trễ, smoke test thất bại, dấu hiệu sai dữ liệu.
2. Chọn cách hoàn tác cho từng thành phần: ứng dụng, cấu hình, cơ sở dữ liệu, cờ tính năng, lưu lượng.
3. Kiểm tra tương thích dữ liệu với phiên bản cũ.
4. Viết các bước thực hiện, mỗi bước có người phụ trách và kết quả mong đợi.
5. Kiểm tra lại sau khi quay lui.
6. Diễn tập trên môi trường thử nghiệm.
7. Ghi người có quyền quyết định quay lui.

Quy tắc: không quay lui bằng cách xóa dữ liệu, không sửa code trong lúc quay lui. Nếu migration không đảo ngược được thì ghi kế hoạch sửa xuôi.
