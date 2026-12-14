Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-002: Hàm tính phần trăm safe_percent(part, total)

Nguồn: lệnh của lead cho DEV-002 (2026-12-14); code hiện có `src/calc.py:1-5` (`safe_divide`); mẫu `docs/tasks/DEV-001/ba.md`. Các giá trị ví dụ tính tay từ công thức, chưa chạy thử (không có công cụ chạy code trong vai trò ba). QA cần chạy lại để xác nhận.

## 1. Bài toán
Người viết code hay cần biết "part chiếm bao nhiêu phần trăm của total". Tính tay `part / total * 100` lỗi khi total = 0, và kết quả có nhiều chữ số lẻ khó đọc. Cần một hàm trả phần trăm đã làm tròn, và trả `None` khi total = 0. Nguồn: lệnh của lead; `src/calc.py:2-4`.

## 2. Tác nhân và mục tiêu
- Tác nhân: lập trình viên dùng `src/calc.py`.
- Mục tiêu: lấy phần trăm làm tròn 2 chữ số thập phân bằng một lời gọi, không bị dừng chương trình khi total = 0.

## 3. User story
- US-1: Là lập trình viên, tôi muốn gọi `safe_percent(part, total)` và nhận phần trăm của part so với total, làm tròn 2 chữ số thập phân, để hiển thị hoặc so sánh ngay.
- US-2: Là lập trình viên, tôi muốn nhận `None` khi total = 0, để chương trình không dừng vì chia cho 0 và tôi phân biệt được "không tính được" với "0%".
- US-3: Là lập trình viên, tôi muốn `safe_percent` dùng lại quy tắc "chia cho 0 trả None" của `safe_divide`, để quy tắc này chỉ có một nơi.

## 4. Luồng
- Luồng chính: người gọi đưa `part`, `total` (total khác 0) → nhận số thực = `part / total * 100`, làm tròn 2 chữ số thập phân.
- Luồng thay thế: total bằng 0 (`0` hoặc `0.0`) → nhận `None`, không có lỗi.

## 5. Tiêu chí chấp nhận (AC)
Quy tắc chốt (lead chốt cách làm tròn ngày 2026-12-14; các mục còn lại ba chốt theo công thức và theo DEV-001):
- Công thức: tính `part / total * 100` rồi mới làm tròn.
- Làm tròn: hàm `round(x, 2)` có sẵn của Python (kiểu banker's rounding). Không tự viết cách làm tròn khác.
- Kiểu trả về: số thực (`float`) khi tính được; `None` khi total = 0. Không bao giờ trả số nguyên.
- Số âm: không chặn, không đổi dấu. Kết quả theo đúng dấu của phép chia.
- part = 0 và total khác 0: trả `0.0`, không phải `None`.

| AC | Given | When | Then | Story |
|---|---|---|---|---|
| AC-1 | part, total nguyên, total khác 0 | `safe_percent(1, 2)` | bằng `50.0`, kiểu số thực | US-1 |
| AC-2 | kết quả chia không hết | `safe_percent(1, 3)` | bằng `33.33` | US-1 |
| AC-3 | kết quả chia không hết, làm tròn lên | `safe_percent(2, 3)` | bằng `66.67` | US-1 |
| AC-4 | part = total | `safe_percent(50, 50)` | bằng `100.0` | US-1 |
| AC-5 | part lớn hơn total | `safe_percent(150, 100)` | bằng `150.0`; không giới hạn ở 100 | US-1 |
| AC-6 | part là số thực | `safe_percent(7.5, 30)` | bằng `25.0` | US-1 |
| AC-7 | part = 0, total khác 0 | `safe_percent(0, 5)` | bằng `0.0`, không phải `None` | US-1 |
| AC-8 | kết quả rất nhỏ, làm tròn về 0 | `safe_percent(1, 100000)` | bằng `0.0` (0.001 làm tròn thành 0.0), không phải `None` | US-1 |
| AC-9 | part âm, total dương | `safe_percent(-1, 4)` | bằng `-25.0` | US-1 |
| AC-10 | part dương, total âm | `safe_percent(1, -4)` | bằng `-25.0` | US-1 |
| AC-11 | part và total đều âm | `safe_percent(-1, -4)` | bằng `25.0` | US-1 |
| AC-12 | total = 0 (nguyên) | `safe_percent(5, 0)` | là `None`, không ném lỗi | US-2 |
| AC-13 | total = 0.0 | `safe_percent(5, 0.0)` | là `None`, không ném lỗi | US-2 |
| AC-14 | part = 0 và total = 0 | `safe_percent(0, 0)` | là `None` (không phải `0.0`) | US-2 |
| AC-15 | `safe_divide` được thay bằng bản giả luôn trả `None` | gọi `safe_percent(1, 2)` | là `None` (chứng tỏ `safe_percent` gọi lại `safe_divide`, không tự chia) | US-3 |

Ghi chú cho QA:
- Ví dụ cố tình tránh các trường hợp "đúng nửa" (như 0.125). Với số thực, kết quả `round` ở các ca này phụ thuộc cách máy lưu số, nên không dùng làm AC. Banker's rounding là hành vi của `round`, không cần test riêng.
- `safe_percent(0, -5)` cho `-0.0`, so sánh bằng `0.0` là đúng. Cách hiển thị dấu của số 0 ngoài phạm vi.
- AC-15 kiểm bằng cách thay thế `safe_divide` trong test, hoặc bằng review code. Đây là ràng buộc của lead, ba không nêu cách cài.

## 6. Ngoài phạm vi
- Đầu vào không phải số (chuỗi, `None`, danh sách...): không có AC, không cam kết hành vi. Lead đã chốt ngày 2026-12-14 (Q-1), giống DEV-001 mục 4.
- `nan`, vô cực, `True/False`.
- Chọn số chữ số thập phân khác 2, hoặc thêm ký hiệu `%`, hoặc định dạng chuỗi.
- Giới hạn kết quả trong 0 đến 100.
- Ghi log, cảnh báo, giao diện.
- Sửa `safe_divide` hay hàm khác trong `src/calc.py`.
- Không tạo `docs/requirements/` cho task này, theo lệnh của lead chỉ ghi trong `docs/tasks/DEV-002/`.

## 7. Đối chiếu với code hiện có
- `safe_percent` chưa có trong `src/calc.py`; đây là hàm mới.
- `safe_divide(a, b)` trả `None` khi `b == 0`, ngược lại trả `a / b` (`src/calc.py:3-5`). Đủ để `safe_percent` dùng lại cho US-2 và US-3.

## 8. Lịch sử Change Request
Chưa có.

## 9. Câu hỏi mở
Không còn câu hỏi mở.
- Q-1 (đã đóng, lead chốt 2026-12-14): đầu vào không phải số nằm ngoài phạm vi, giống DEV-001. Không thêm AC. Nếu sau này cần xử lý, đó là Change Request và cần người quản lý duyệt.

## 10. Chuyển giao
- `qa`: AC-1 đến AC-15; xem ghi chú ở mục 5.
- `junior-developer`: hỏi trực tiếp ba khi chưa rõ.
- `senior-developer`: rà tính khả thi; đặc tả không nêu cách làm.
- `designer`: không cần, task không có giao diện.

Trạng thái đặc tả: Ready.
