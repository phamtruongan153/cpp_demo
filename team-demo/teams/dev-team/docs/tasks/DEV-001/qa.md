Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-001: qa

**Kết luận phát hành: ĐẠT** (task nhỏ, không có lỗi, không có điểm cần sửa).

Nguồn: `docs/tasks/DEV-001/ba.md` (AC-1 đến AC-8, mục 6 Ngoài phạm vi), `docs/tasks/DEV-001/junior-developer.md`, `src/calc.py`, `tests/test_calc.py`, commit `6c81c1e`. Mọi kết quả dưới đây do qa tự chạy lại ngày 2026-12-14.

## 1. Rà đặc tả (review-test-basis)
- Mỗi AC là một lệnh gọi và một kết quả cụ thể, kiểm thử được. Không có AC mơ hồ.
- Q-1 đến Q-3 đã được lead chốt (ba.md mục 8). Không còn câu hỏi mở.
- Biên đã có trong AC: b = 0 và 0.0, a = 0, 0/0, số âm, số thực. Biên ngoài AC qa tự thử ở mục 4.

## 2. Bảng truy vết AC -> test
| AC | Test trong `tests/test_calc.py` | Kiểm đúng giá trị? |
|---|---|---|
| AC-1 | `test_divides_integers_exactly` (dòng 11) | Có: `== 2.0` và kiểm kiểu `float` |
| AC-2 | `test_divides_integers_with_fraction` (dòng 15) | Có: `== 0.5` |
| AC-3 | `test_returns_none_when_divisor_is_zero_int` (dòng 18) | Có: `assertIsNone`; có ném lỗi thì test lỗi |
| AC-4 | `test_returns_none_when_divisor_is_zero_float` (dòng 21) | Có: `assertIsNone` |
| AC-5 | `test_zero_dividend_gives_zero_not_none` (dòng 24) | Có: không phải `None` và `== 0.0` |
| AC-6 | `test_zero_divided_by_zero_returns_none` (dòng 29) | Có: `assertIsNone` |
| AC-7 | `test_negative_numbers` (dòng 32) | Có: ba giá trị `-2.0`, `-2.0`, `2.0` |
| AC-8 | `test_divides_floats` (dòng 37) | Có: `== 3.0` |

Mỗi AC có ít nhất một test. Không AC nào thiếu. Không test nào chỉ chạy qua mà không khẳng định.

## 3. Chạy lại test (lệnh thật)
Lệnh (trong `teams/dev-team`): `python3 -m unittest discover -s tests -v`

```
test_divides_floats ... ok
test_divides_integers_exactly ... ok
test_divides_integers_with_fraction ... ok
test_negative_numbers ... ok
test_returns_none_when_divisor_is_zero_float ... ok
test_returns_none_when_divisor_is_zero_int ... ok
test_zero_divided_by_zero_returns_none ... ok
test_zero_dividend_gives_zero_not_none ... ok

Ran 8 tests in 0.000s
OK
```

Kiểm chứng test có bắt được code sai (qa làm trên bản sao trong thư mục tạm, không đụng `src/`):
- Đổi điều kiện thành `if not b or a == 0:` -> `Ran 8 tests`, `FAILED (failures=1)`.
- Đổi `a / b` thành `a // b` -> `Ran 8 tests`, `FAILED (failures=2)`.
Vậy test không chạy suông.

## 4. Ca biên ngoài bảng AC
Lệnh: `python3 -c "..."` (import `safe_divide` từ `src/calc.py`).

| Lệnh gọi | Kết quả |
|---|---|
| `safe_divide(0, 5)` | `0.0` (float) |
| `safe_divide(-6, 3)` | `-2.0` (float) |
| `safe_divide(1, 0.0)` | `None` |
| `safe_divide(5, 2)` | `2.5` (float) |
| `safe_divide(6, 3)` | `2.0` (float) |
| `safe_divide(0, 0)` | `None` |
| `safe_divide(0.0, -0.0)` | `None` |
| `safe_divide(1, -0.0)` | `None` |
| `safe_divide(7.5, 2.5)` | `3.0` (float) |

Mọi kết quả đúng như mong đợi. `-0.0` cũng được coi là 0 (hợp lý, thuộc "b bằng 0").

Hành vi thừa ngoài phạm vi: không có. `src/calc.py` chỉ có đúng một tên công khai `safe_divide`, không log, không làm tròn, không kiểm kiểu đầu vào. Hàm 5 dòng.

## 5. Git
Lệnh: `git branch --show-current`, `git show --stat 6c81c1e`, `git log --oneline --all --decorate`, `git branch -r`.
- Nhánh hiện tại: `feat/DEV-001-safe-divide`. Đúng quy ước.
- Commit `6c81c1e` (`feat: thêm hàm safe_divide`, conventional commit, không nhắc AI) chỉ có 4 file, đều của task: `docs/tasks/DEV-001/ba.md`, `docs/tasks/DEV-001/junior-developer.md`, `src/calc.py`, `tests/test_calc.py` (162 dòng thêm, 0 xóa).
- Chưa push: chỉ có `origin/main` ở remote, không có `origin/feat/DEV-001-safe-divide`.
- `main` không bị đụng: `main` = `origin/main` = `1619411`, đúng là điểm tách của nhánh.
- Cây làm việc: `git status --short -- src tests docs` không có thay đổi chưa commit ở các đường dẫn của task.

## 6. Lỗi
Không có lỗi. Không cần dùng report-bug.

## 7. Còn thiếu / lưu ý (không chặn)
- Chưa có review của senior-developer (`review-code`): chưa có kết quả. Đây là bước khác, không thuộc kết luận của qa.
- Chưa có CI/PR: chưa có kết quả (devops mở PR).
- Máy không có pytest, test dùng `unittest` của thư viện chuẩn. Lệnh chạy ghi ở mục 3.
- File `qa.md` này chưa được commit (qa không commit; devops sẽ commit).
- Ngoài phạm vi, không kiểm: đầu vào không phải số, `nan`, vô cực, `True/False` (lead đã chốt Q-1, Q-2).

## 8. Kết luận
ĐẠT. Lý do: 8/8 AC có test kiểm đúng giá trị; 8/8 test qua khi qa tự chạy lại; hai thử đột biến đều bị test bắt; ca biên đúng; không có hành vi thừa; git đúng nhánh, commit chỉ chứa file task, chưa push, main nguyên vẹn.
