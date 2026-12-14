Trạng thái: sẵn sàng xem xét
Ngày: 2026-12-14

# DEV-001: Kế hoạch kỹ thuật safe_divide(a, b)

Nguồn: `docs/tasks/DEV-001/ba.md:15-25` (AC-1 đến AC-8), `src/calc.py:1-5`, `tests/test_calc.py:10-38`.

## 1. Hiện trạng
- Hàm đã có: `if b == 0: return None` rồi `return a / b`. Nguồn: `src/calc.py:3-5`.
- Đã có 8 test, mỗi test ứng với một AC. Nguồn: `tests/test_calc.py:11-38`.
- Đã chạy `python3 -m unittest tests.test_calc`: 8 test, OK (2026-12-14).
- Kết luận: code hiện có đã đáp ứng AC-1 đến AC-8. Không cần viết code mới.

## 2. Phương án
- Phương án A (chọn): giữ nguyên `src/calc.py`. So sánh `b == 0` rồi chia. Đơn giản nhất, đúng AC. Nguồn: `src/calc.py:3-5`.
- Phương án B (bỏ): bắt `ZeroDivisionError` bằng try/except. Dài hơn, cùng kết quả cho AC. Không có lợi ích thêm.
- Phương án C (bỏ): thêm kiểm tra kiểu đầu vào. Ngoài phạm vi theo lead. Nguồn: `ba.md:29-35`.

## 3. Chia task nhỏ
| Task | Việc | Tiêu chí xong | Người làm |
|---|---|---|---|
| T-1 | Không đổi code. Xác nhận 8 test đạt trên nhánh hiện tại | `unittest` OK, 8 test | chưa giao (lead quyết) |
| T-2 | (Tùy chọn) Thêm test cho hành vi ngoài phạm vi, nếu lead muốn khóa lại | Chỉ làm khi lead đồng ý, xem câu hỏi Q-A | chưa giao |

Chưa giao việc cho ai. Lead quyết.

## 4. Điểm đặc tả chưa rõ
| # | Câu hỏi | Ai trả lời |
|---|---|---|
| Q-A | Có cần test khóa hành vi ngoài phạm vi (`b=-0.0`, `b=False`) không? Hiện đã chạy thử: cả hai trả `None`. Nếu không khóa, ai đổi code sau này có thể đổi hành vi mà không bị bắt. | lead |
| Q-B | `a = nan` với `b = 0` trả `None`. `b = nan` trả `nan`, không phải `None`. Đây là ngoài phạm vi, chỉ báo để biết. Chấp nhận như vậy? | lead (ba xác nhận nếu cần) |
| Q-C | Đầu vào không phải số (ví dụ `'a'`) làm `TypeError` nổi lên. Đã chạy thử. Ngoài phạm vi, nhưng nên ghi rõ trong docstring hay để nguyên? | lead |

Kết quả chạy thử Q-A, Q-B, Q-C: lệnh `safe_divide(1,-0.0)`, `(1,False)`, `(nan,0)`, `(1,nan)`, `('a',2)` trên `src/calc.py`, ngày 2026-12-14.

## 5. Ước lượng
- T-1: 5 đến 10 phút.
- T-2 (nếu làm): 15 đến 30 phút.
- Tổng: 5 đến 40 phút. Khoảng rộng vì T-2 chưa được duyệt.

## 6. Rủi ro
- Thấp: hàm 3 dòng, không phụ thuộc ngoài. Nguồn: `src/calc.py:1-5`.
- Trung bình thấp: hành vi ngoài phạm vi (Q-A, Q-B, Q-C) chưa có test. Có thể bị đổi vô tình.
- Thấp: so sánh số thực dùng `==`, các AC cho kết quả chính xác nên không cần dung sai. Nguồn: `ba.md:27`.
- Lưu ý: `ba.md` mục 6 nói "chưa chạy thử" các hành vi ngoài phạm vi. Nay đã chạy thử và khớp suy luận của ba (`-0.0`, `False` trả `None`; `'a'` ném lỗi).
- Chưa có dữ liệu về hiệu năng. Không cần, task không có yêu cầu hiệu năng.

## 7. Bàn giao
- `qa`: AC-1 đến AC-8 đã có test đạt. Chờ lead giao.
- `devops`: không có thay đổi cấu hình, biến môi trường hay thư viện.

[RULE-OK]
