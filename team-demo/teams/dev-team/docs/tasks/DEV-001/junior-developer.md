Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-001: junior-developer

Nguồn: `docs/tasks/DEV-001/ba.md` (AC-1 đến AC-8, mục Ngoài phạm vi).

## Đã làm
- Thêm `safe_divide(a, b)` vào `src/calc.py`: trả `None` khi `b == 0`, ngược lại trả `a / b`.
- Thêm 8 test vào `tests/test_calc.py`, mỗi test ứng với một AC (AC-7 gom ba lệnh gọi trong một test).
- Dùng `unittest` vì máy không có pytest (lệnh `python3 -m pytest --version` báo "No module named pytest"; Python 3.15.2).
- Không xử lý nan, vô cực, True/False, đầu vào không phải số (ngoài phạm vi).

## Các trường hợp đã tự kiểm thử
| AC | Lệnh gọi | Kết quả mong đợi | Kết quả thật |
|---|---|---|---|
| AC-1 | `safe_divide(6, 3)` | `2.0` (kiểu float) | đạt |
| AC-2 | `safe_divide(1, 2)` | `0.5` | đạt |
| AC-3 | `safe_divide(1, 0)` | `None` | đạt |
| AC-4 | `safe_divide(1, 0.0)` | `None` | đạt |
| AC-5 | `safe_divide(0, 5)` | `0.0`, không phải `None` | đạt |
| AC-6 | `safe_divide(0, 0)` | `None` | đạt |
| AC-7 | `(-6,3)`, `(6,-3)`, `(-6,-3)` | `-2.0`, `-2.0`, `2.0` | đạt |
| AC-8 | `safe_divide(7.5, 2.5)` | `3.0` | đạt |

## Lệnh test và kết quả
Lệnh (chạy trong `teams/dev-team`): `python3 -m unittest discover -s tests -v`

1. Trước khi có hàm: `ModuleNotFoundError: No module named 'calc'`, `FAILED (errors=1)`.
2. Sau khi có hàm: `Ran 8 tests in 0.000s` / `OK`.
3. Cố ý sai (đổi `if b == 0:` thành `if a == 0:`): `Ran 8 tests`, `FAILED (failures=1, errors=2)`. Ba test lỗi: `test_returns_none_when_divisor_is_zero_float`, `test_returns_none_when_divisor_is_zero_int`, `test_zero_dividend_gives_zero_not_none`.
4. Đã hoàn lại code đúng, chạy lại: `Ran 8 tests` / `OK`.

## Git
- Nhánh: `feat/DEV-001-safe-divide` (tạo từ main, giữ nguyên thay đổi chưa commit của người khác).
- Commit: xem hash trong tin nhắn báo lead (hash không thể nằm trong chính commit chứa file này).
- Chỉ `git add` ba đường dẫn của task. Chưa push, chưa merge.

## Còn thiếu
- Chưa có review của senior-developer (`review-code`): chưa có kết quả.
- Chưa có kết luận của qa: chưa có kết quả.
- Chưa có CI/PR: chưa có kết quả.
