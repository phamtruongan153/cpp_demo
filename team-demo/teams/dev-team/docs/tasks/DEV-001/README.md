Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-001: hàm safe_divide(a, b)

## Lệnh gốc
Thêm hàm `safe_divide(a, b)` vào `src/calc.py`: trả thương của a chia b, trả `None` khi b = 0 (không báo lỗi).

## Kết luận
QA ghi ĐẠT. Nhánh `feat/DEV-001-safe-divide`, commit `6c81c1e` (code) cùng commit docs đi kèm trong PR.

## File và kiểm tra
| File | Kết luận |
|---|---|
| `docs/tasks/DEV-001/ba.md` | Đặc tả Ready, 8 AC, Q-1 đến Q-3 đã chốt |
| `docs/tasks/DEV-001/junior-developer.md` | Đã làm hàm và 8 test, tự kiểm thử đạt |
| `docs/tasks/DEV-001/qa.md` | ĐẠT: 8/8 AC có test, không có lỗi |
| `src/calc.py` | Hàm `safe_divide` 5 dòng, không có hành vi thừa |
| `tests/test_calc.py` | 8 test, mỗi AC một test |

## Bằng chứng
Lệnh (trong `teams/dev-team`): `python3 -m unittest discover -s tests -v`
Kết quả (qa.md mục 3): `Ran 8 tests` / `OK`. Hai thử đột biến đều bị test bắt (`FAILED`).

## Phần còn mở
- Chưa có review-code của senior-developer: task nhỏ, lead quyết định bỏ.
- Chưa có CI: chưa có kết quả.
- Ngoài phạm vi (lead chốt): đầu vào không phải số, nan, vô cực, True/False.
- Chưa merge: chỉ người quản lý được merge.
