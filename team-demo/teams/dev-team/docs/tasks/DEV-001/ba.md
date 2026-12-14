Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-001: Hàm chia an toàn safe_divide(a, b)

Nguồn: lệnh của lead cho task DEV-001. Chưa có file nào trong `src/`, `tests/`, `docs/` để đối chiếu (đã kiểm tra, không thấy file).

## 1. Bài toán
Phép chia thông thường báo lỗi khi số chia bằng 0 và làm dừng chương trình gọi nó. Người viết code cần một hàm chia mà khi b = 0 thì trả về giá trị "không có kết quả" (`None`) thay vì báo lỗi.

## 2. Tác nhân và mục tiêu
- Người dùng: lập trình viên gọi hàm `safe_divide(a, b)` trong `src/calc.py`.
- Mục tiêu: chia a cho b và nhận kết quả. Khi b = 0 thì nhận `None`, chương trình không bị dừng.

## 3. User story
- US-1: Là lập trình viên, tôi muốn gọi `safe_divide(a, b)` và nhận thương của a chia b, để dùng kết quả ngay.
- US-2: Là lập trình viên, tôi muốn nhận `None` khi b = 0, để chương trình không bị dừng vì lỗi chia cho 0.

## 4. Luồng
- Luồng chính: gọi `safe_divide(a, b)` với b khác 0, nhận thương dạng số thực.
- Luồng thay thế: gọi với b bằng 0 (`0` hoặc `0.0`), nhận `None`.
- Luồng ngoài phạm vi: đầu vào không phải số (xem mục 6).

## 5. Tiêu chí chấp nhận (AC)
Mỗi AC là một lệnh gọi và một kết quả quan sát được. Đây cũng là danh sách ví dụ cho test trong `tests/test_calc.py`.

| AC | Given | When | Then | Story |
|---|---|---|---|---|
| AC-1 | a và b là số nguyên, b khác 0 | gọi `safe_divide(6, 3)` | kết quả bằng `2.0` | US-1 |
| AC-2 | a, b là số nguyên, chia không hết | gọi `safe_divide(1, 2)` | kết quả bằng `0.5` | US-1 |
| AC-3 | b = 0 (số nguyên) | gọi `safe_divide(1, 0)` | kết quả `is None` và không có lỗi nào được ném ra | US-2 |
| AC-4 | b = 0.0 (số thực) | gọi `safe_divide(1, 0.0)` | kết quả `is None` và không có lỗi | US-2 |
| AC-5 | a = 0, b khác 0 | gọi `safe_divide(0, 5)` | kết quả bằng `0.0` (không phải `None`) | US-1 |
| AC-6 | a = 0 và b = 0 | gọi `safe_divide(0, 0)` | kết quả `is None` | US-2 |
| AC-7 | a hoặc b là số âm | gọi `safe_divide(-6, 3)`, `safe_divide(6, -3)`, `safe_divide(-6, -3)` | lần lượt bằng `-2.0`, `-2.0`, `2.0` | US-1 |
| AC-8 | a, b là số thực | gọi `safe_divide(7.5, 2.5)` | kết quả bằng `3.0` | US-1 |

Quy ước so sánh: với số thực, test so sánh bằng đúng giá trị ở các ví dụ trên. Các ví dụ đã chọn sao cho kết quả chính xác, không cần dung sai.

## 6. Phạm vi và ngoài phạm vi
Trong phạm vi:
- Thêm hàm `safe_divide(a, b)` vào `src/calc.py`.
- Thêm test cho các AC ở trên vào `tests/test_calc.py`.

Ngoài phạm vi:
- Xử lý đầu vào không phải số (chuỗi, `None`, danh sách...). Giả định: hàm không cam kết hành vi nào cho các đầu vào này. Test không kiểm tra chúng. Đây là giả định của ba, chờ lead xác nhận (câu hỏi Q-1).
- Giá trị đặc biệt `nan`, vô cực, `True/False`: không xử lý riêng, không có AC (lead quyết, Q-2).
- Ghi log, cảnh báo, hoặc giao diện cho trường hợp b = 0.
- Làm tròn kết quả.
- Sửa các hàm khác trong `src/calc.py`.

## 7. Giả định
- Giá trị trả về khi chia được luôn là số thực (AC-1 cho `2.0`, không phải `2`). Lead đã nêu ví dụ `safe_divide(6,3)=2.0`.
- Số chia b "bằng 0" gồm cả `0` và `0.0`.

## 8. Câu hỏi đã chốt
Không còn câu hỏi mở. Lead đã quyết ngày 2026-12-14:

| # | Câu hỏi | Quyết định của lead |
|---|---|---|
| Q-1 | Đầu vào không phải số | Ngoài phạm vi. Hàm không cam kết hành vi nào. |
| Q-2 | `nan`, vô cực, `True/False` | Ngoài phạm vi. Không thêm AC. |
| Q-3 | Có tạo `docs/requirements/` không | Không tạo. Task nhỏ, chỉ cần `docs/tasks/DEV-001/ba.md`. |

## 9. Lịch sử Change Request
Chưa có.

## 10. Chuyển giao
- `qa`: AC-1 đến AC-8 để rà khả năng kiểm thử.
- `senior-developer`: rà tính khả thi (đặc tả không nêu cách làm).
- `designer`: không cần, task không có giao diện.

Trạng thái đặc tả: Ready (lead đã chốt Q-1 đến Q-3 ngày 2026-12-14).
