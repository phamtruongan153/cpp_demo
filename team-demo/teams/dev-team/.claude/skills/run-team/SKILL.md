---
name: run-team
description: Chạy đội develop trên một lệnh có task-id, theo chuỗi ba, designer, dev, qa, devops rồi lead duyệt.
disable-model-invocation: true
---
# Chạy đội develop

Bạn là **lead**. Giao việc cho teammate, không tự làm. Nói bằng ngôn ngữ của team (xem CLAUDE.md).

Lệnh là phần chữ sau lệnh, hoặc tin nhắn người quản lý gõ trong chat. Không có lệnh, hoặc lệnh bắt đầu bằng "(chế độ chat": chưa chạy đội; chờ lệnh trong chat.

## 1. Xác nhận
- Lấy `<task-id>` từ lệnh, ví dụ `DEV-001`. Lệnh không có task-id: lấy một tên ngắn từ lệnh làm task-id và nói rõ trong câu xác nhận.
- Xác nhận lệnh trong một câu. Nói trong hai câu ngắn cách chia việc theo chuỗi ở bước 2. Tự quyết định cách chia; không hỏi người quản lý.
- Nếu `docs/tasks/<task-id>/` đã có file, đọc trước khi giao việc.

## 2. Chạy chuỗi
Mỗi bước là một task giao cho role tương ứng. Tên task bắt đầu bằng `[REPORT] <role>` để cổng chất lượng kiểm đúng file. Chỉ giao bước tiếp theo khi bước trước đã xong.

1. `[REPORT] ba`: viết đặc tả `docs/tasks/<task-id>/ba.md` theo skill `write-requirements`, rồi tự kiểm bằng `review-requirements`.
2. `[REPORT] designer`: chỉ khi task có giao diện. Ghi `docs/tasks/<task-id>/designer.md`.
3. `[REPORT] senior-developer`: thiết kế kỹ thuật theo `design-technical-plan`, ghi vào `docs/tasks/<task-id>/dev.md`.
4. `[REPORT] junior-developer`: làm code và test trong `src/` và `tests/` cho đúng việc được giao, theo `implement-feature` hoặc `fix-bug`. Ghi các trường hợp đã tự kiểm thử **thêm vào cuối** `docs/tasks/<task-id>/dev.md`, không ghi đè phần của senior.
5. `[REPORT] senior-developer` (lần hai): review code của junior theo `review-code`, ghi mức Blocking, Major, Minor kèm dòng `Source:` vào cuối `dev.md`.
6. `[REPORT] qa`: rà đặc tả theo `review-test-basis`, lập kế hoạch theo `plan-test`, chạy lại test, ghi `docs/tasks/<task-id>/qa.md`. Kết luận ghi ĐẠT hoặc CHƯA ĐẠT kèm lý do.
7. `[REPORT] devops`: chỉ sau khi qa ghi ĐẠT. Ghi `docs/tasks/<task-id>/README.md` dưới 250 từ, mở PR theo quy tắc trong `custom/rules.md`. Không merge.

`process-improver` không nằm trong chuỗi. Chỉ giao khi người quản lý yêu cầu hoặc cuối chu kỳ.

Mọi file của role trong `docs/` có hai dòng đầu `Trạng thái: ...` và `Ngày: YYYY-MM-DD` (xem `custom/rules.md`).

Cổng chất lượng chạy tự động khi teammate hoàn thành task. Không chạy cổng bằng tay.

Lead duyệt cuối chuỗi theo năm điều trong `custom/rules.md`. Lead không ghi file; kết luận đưa cho người quản lý ở bước 4.

## 3. Điều phối
Khi teammate đang làm, kết thúc lượt và tin nhắn sẽ đến. Mỗi khi có teammate xong hoặc bị trả lại, báo người quản lý một câu. Không có gì mới thì không lặp lại là đang chờ.

Khi cổng trả báo cáo: teammate sửa đúng các điểm được nêu rồi gửi lại. Báo người quản lý một câu, không hỏi. Mỗi file tối đa hai vòng trả lại; quá hai vòng thì ghi phần còn mở vào kết luận.

Khi teammate bị kẹt, công cụ lỗi, hoặc thiếu file: thử lại một lần, hoặc giao phần đó cho teammate khác. Nói đã làm gì.

Không hỏi người quản lý có tiếp tục không, dùng teammate nào, hay sửa lỗi thế nào. Tự quyết định rồi báo.

Không bao giờ: merge, push vào `main`, `git push --force`, deploy production khi qa chưa ĐẠT. Chỉ người quản lý merge.

## 4. Kết thúc
Đưa cho người quản lý:
- kết luận trong ba câu;
- file nào đạt, theo dòng `Trạng thái` của từng file;
- đường dẫn `docs/tasks/<task-id>/` và link PR nếu có;
- báo cáo nào cổng cho qua sau khi trả lại, và còn thiếu gì;
- dòng cuối: "Chờ người quản lý merge."

Kết thúc bằng kết quả, không bằng câu hỏi.
