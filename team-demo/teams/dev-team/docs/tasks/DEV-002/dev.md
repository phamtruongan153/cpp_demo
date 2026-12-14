Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-002: Thiết kế kỹ thuật safe_percent(part, total)

Nguồn: `docs/tasks/DEV-002/ba.md` (đặc tả Ready, AC-1 đến AC-15); code hiện có `src/calc.py:1-5`; test hiện có `tests/test_calc.py:1-42`. Chưa chạy code nào trong bước thiết kế này. Các giá trị tính tay, junior chạy test để xác nhận.

## Context
- `src/calc.py` chỉ có `safe_divide(a, b)`: trả `None` khi `b == 0`, ngược lại `a / b` (`src/calc.py:3-5`). Phép `/` của Python luôn trả `float`.
- `tests/test_calc.py` dùng `unittest`, thêm `src/` vào `sys.path`, import `from calc import safe_divide` (`tests/test_calc.py:5-7`). Mỗi ca là một method `test_...` trong một class.
- Cần hàm mới `safe_percent(part, total)`. Không đổi `safe_divide`.

## Options
- Phương án A (chọn): `safe_percent` gọi `safe_divide(part, total)`, nếu kết quả `None` thì trả `None`, ngược lại trả `round(ratio * 100, 2)`. Quy tắc chia cho 0 chỉ có một nơi (US-3, AC-15).
- Phương án B (bỏ): tự kiểm `total == 0` rồi tính `part / total * 100`. Trùng quy tắc với `safe_divide`, trái US-3 và AC-15.
- Phương án C (bỏ): tính `part * 100 / total`. Khác công thức đặc tả (`part / total * 100`, ba.md mục 5), có thể ra kết quả khác ở chữ số cuối.

Chọn A vì đơn giản nhất và đúng đặc tả.

## Design
Thêm vào cuối `src/calc.py`, cùng phong cách docstring tiếng Việt như `safe_divide`:

- Chữ ký: `safe_percent(part, total)`.
- Bước 1: `ratio = safe_divide(part, total)`.
- Bước 2: nếu `ratio is None` trả `None`. Dùng `is None`, không dùng `if not ratio`, vì ratio = `0.0` là kết quả hợp lệ (AC-7, AC-8).
- Bước 3: trả `round(ratio * 100, 2)`.

Điểm cần chú ý:
- **Gọi `safe_divide` theo tên trong cùng module** (lookup toàn cục lúc chạy). Đừng gán nó vào biến mặc định hay bản sao. Nhờ vậy test AC-15 thay được `calc.safe_divide`.
- **Làm tròn:** chỉ dùng `round(x, 2)` có sẵn. Không tự viết, không dùng `Decimal`, không dùng `math.floor/ceil`. Đã chốt bởi lead ngày 2026-12-14 (ba.md mục 5).
- **Thứ tự:** nhân 100 trước rồi mới làm tròn; chia trước, nhân sau (`ratio * 100`).
- **Số âm:** không chặn, không `abs()`, không đổi dấu. Dấu theo phép chia (AC-9 đến AC-11).
- **Kiểu trả về:** `float` hoặc `None`. `ratio` đã là `float` nên `round(ratio * 100, 2)` là `float`; không ép kiểu thêm, không trả `int`.
- **Không kiểm đầu vào** (không phải số, nan, bool): ngoài phạm vi (ba.md mục 6). Không thêm `try/except`, không thêm `isinstance`.
- Không giới hạn kết quả ở 100 (AC-5). Không thêm ký hiệu `%`.

Giá trị tính tay để đối chiếu:

| Gọi | Mong đợi |
|---|---|
| `safe_percent(1, 2)` | `50.0` |
| `safe_percent(1, 3)` | `33.33` |
| `safe_percent(2, 3)` | `66.67` |
| `safe_percent(1, 100000)` | `0.0` |
| `safe_percent(0, 0)` | `None` |

## Task for junior-developer (TASK-DEV-002-1)
Một task nhỏ, do `junior-developer` làm. Quy trình: viết test trước, thấy test thất bại, rồi viết code tối thiểu (skill `implement-feature`).

Được sửa: `src/calc.py`, `tests/test_calc.py`. Không sửa file khác. Không sửa `safe_divide` và các test cũ.

Việc làm:
1. Trong `tests/test_calc.py`: đổi import thành `from calc import safe_divide, safe_percent  # noqa: E402`. Thêm `import calc` và `from unittest import mock` nếu cần cho AC-15.
2. Thêm class `SafePercentTest` với một test cho mỗi nhóm AC (xem bảng dưới).
3. Chạy test, xác nhận các test mới thất bại vì chưa có `safe_percent`.
4. Thêm `safe_percent` vào `src/calc.py` theo mục Design.
5. Chạy lại toàn bộ test, tất cả phải qua.
6. Ghi kết quả vào `docs/tasks/DEV-002/` theo quy ước của lead (hoặc báo lại cho senior bằng SendMessage). Hỏi `ba` trực tiếp bằng SendMessage khi chưa rõ đặc tả, hỏi senior khi chưa rõ cách làm.

Gợi ý nhóm test:

| Test | AC | Ghi chú |
|---|---|---|
| tính nguyên, kiểu float | AC-1 | `assertEqual(..., 50.0)` và `assertIsInstance(..., float)` |
| làm tròn xuống, làm tròn lên | AC-2, AC-3 | 33.33 và 66.67 |
| bằng nhau, lớn hơn total | AC-4, AC-5 | 100.0 và 150.0 |
| part là số thực | AC-6 | `safe_percent(7.5, 30) == 25.0` |
| part = 0 | AC-7 | `assertIsNotNone` và `== 0.0` |
| kết quả rất nhỏ | AC-8 | `== 0.0`, không phải `None` |
| số âm (ba trường hợp) | AC-9, AC-10, AC-11 | -25.0, -25.0, 25.0 |
| total = 0, 0.0 | AC-12, AC-13 | `assertIsNone` |
| 0 chia 0 | AC-14 | `assertIsNone`, không phải `0.0` |
| dùng lại `safe_divide` | AC-15 | thay `calc.safe_divide` bằng bản giả luôn trả `None`, ví dụ `with mock.patch("calc.safe_divide", return_value=None):` rồi `assertIsNone(safe_percent(1, 2))` |

Tiêu chí chấp nhận của task:
- `safe_percent` có trong `src/calc.py`, gọi `safe_divide`, không tự kiểm `total == 0`.
- Mỗi AC-1 đến AC-15 có ít nhất một assert trong `tests/test_calc.py`.
- Lệnh chạy test: `python3 -m unittest discover -s tests -v` (chạy từ thư mục `teams/dev-team`). Tất cả test cũ và mới qua. Báo lại lệnh đã chạy và kết quả thật.
- Không có test nào bị bỏ hay nới lỏng. `safe_divide` và test cũ không đổi.
- Không dùng `==` với số thực không an toàn: chỉ dùng các giá trị trong bảng AC (đã tránh ca "đúng nửa").
- Commit theo conventional commit (ví dụ `feat: thêm hàm safe_percent`), không ghi chú về AI. Nhánh và PR theo `custom/rules.md`; devops lo PR.

## Estimate
Khoảng 30 đến 60 phút cho junior (khoảng, chưa đo). Rủi ro thấp: một hàm 4 dòng, không đụng module khác.

## Risks
- AC-15 sai nếu `safe_percent` gọi `safe_divide` qua bản sao tên khác. Giảm thiểu: gọi trực tiếp tên `safe_divide`; senior kiểm khi review.
- Sai số số thực ở chữ số cuối. Giảm thiểu: các AC đã tránh ca "đúng nửa"; không tự làm tròn cách khác.

## Handover
- `junior-developer`: TASK-DEV-002-1 ở trên.
- `qa`: kiểm AC-1 đến AC-15 sau khi dev báo xong; báo lỗi thẳng cho dev.
- `devops`: không có thay đổi cấu hình, biến môi trường hay thư viện phụ thuộc (chỉ dùng thư viện chuẩn Python). Mở PR theo quy trình.
- `senior-developer`: review code của junior ở lần hai, ghi vào cuối file này.

Câu hỏi mở: không có.

[RULE-OK]
