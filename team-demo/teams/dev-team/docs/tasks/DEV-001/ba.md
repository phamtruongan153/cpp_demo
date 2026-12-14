Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-001: Hàm chia an toàn safe_divide(a, b)

Nguồn: lệnh của lead cho DEV-001; code hiện có `src/calc.py:1-5`; test hiện có `tests/test_calc.py:10-38`. Đã đối chiếu đặc tả với code: AC-1 đến AC-8 khớp hành vi thực tế (mục 6).

## 1. Bài toán
Phép chia thường báo lỗi khi b = 0 và làm dừng chương trình. Người viết code cần hàm chia trả về `None` khi b = 0, thay vì báo lỗi. Nguồn: `src/calc.py:2-4`.

## 2. User story
- US-1: Là lập trình viên, tôi muốn gọi `safe_divide(a, b)` và nhận thương a chia b, để dùng kết quả ngay.
- US-2: Là lập trình viên, tôi muốn nhận `None` khi b = 0, để chương trình không bị dừng vì lỗi chia cho 0.

## 3. Tiêu chí chấp nhận (AC)
| AC | Given | When | Then | Story | Nguồn test |
|---|---|---|---|---|---|
| AC-1 | a, b nguyên, b khác 0 | `safe_divide(6, 3)` | bằng `2.0`, kiểu số thực | US-1 | `tests/test_calc.py:11-13` |
| AC-2 | a, b nguyên, chia không hết | `safe_divide(1, 2)` | bằng `0.5` | US-1 | `tests/test_calc.py:15-16` |
| AC-3 | b = 0 (nguyên) | `safe_divide(1, 0)` | là `None`, không ném lỗi | US-2 | `tests/test_calc.py:18-19` |
| AC-4 | b = 0.0 | `safe_divide(1, 0.0)` | là `None`, không ném lỗi | US-2 | `tests/test_calc.py:21-22` |
| AC-5 | a = 0, b khác 0 | `safe_divide(0, 5)` | bằng `0.0`, không phải `None` | US-1 | `tests/test_calc.py:24-27` |
| AC-6 | a = 0 và b = 0 | `safe_divide(0, 0)` | là `None` | US-2 | `tests/test_calc.py:29-30` |
| AC-7 | a hoặc b âm | `safe_divide(-6, 3)`, `(6, -3)`, `(-6, -3)` | lần lượt `-2.0`, `-2.0`, `2.0` | US-1 | `tests/test_calc.py:32-35` |
| AC-8 | a, b là số thực | `safe_divide(7.5, 2.5)` | bằng `3.0` | US-1 | `tests/test_calc.py:37-38` |

Các ví dụ cho kết quả chính xác, so sánh bằng, không cần dung sai.

## 4. Ngoài phạm vi
Lead đã chốt ngày 2026-12-14 (Q-1, Q-2). Không có AC, không có cam kết cho:
- Đầu vào không phải số (chuỗi, `None`, danh sách...).
- `nan`, vô cực, `True/False`.
- Ghi log, cảnh báo, giao diện cho trường hợp b = 0.
- Làm tròn kết quả.
- Sửa hàm khác trong `src/calc.py`.

Q-3: không tạo `docs/requirements/`, task nhỏ.

## 5. Giả định
- Khi chia được, kết quả luôn là số thực. Nguồn: lệnh của lead (`safe_divide(6,3)=2.0`); code dùng `a / b` (`src/calc.py:5`).
- b "bằng 0" gồm `0` và `0.0`. Nguồn: `src/calc.py:3`.

## 6. Đối chiếu với code hiện có
- Không có chỗ lệch với AC-1 đến AC-8. Code `src/calc.py:3-5` cho đúng kết quả ở cả tám AC.
- Hành vi ngoài phạm vi, chỉ để biết, không thành cam kết (suy ra từ `src/calc.py:3`, chưa chạy thử):
  - `b = False` hoặc `b = -0.0` cũng bằng 0 nên trả `None`.
  - Đầu vào không phải số có thể làm `a / b` ném lỗi.

## 7. Lịch sử Change Request
Chưa có.

## 8. Câu hỏi mở
Không có.

## 9. Chuyển giao
- `qa`: AC-1 đến AC-8.
- `senior-developer`: rà tính khả thi; đặc tả không nêu cách làm.
- `designer`: không cần, task không có giao diện.

Trạng thái đặc tả: Ready.
