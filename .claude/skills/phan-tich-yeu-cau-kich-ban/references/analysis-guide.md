# Hướng dẫn phân tích (bước 2–6)

## Bước 2 – Phân loại

Xác định và ghi lại:

| Trường | Giá trị gợi ý |
| --- | --- |
| Loại sản phẩm | web app, mobile app, chatbot, công cụ nội bộ, API, game, pipeline dữ liệu, tích hợp hệ thống |
| Nền tảng | web, iOS, Android, desktop, Slack/Zalo/Telegram, CLI |
| Có AI không | có hoặc không; nếu có, AI làm việc gì |
| Miền nghiệp vụ | bán lẻ, giáo dục, y tế, tài chính, văn hóa, nội bộ doanh nghiệp... |
| Độ phức tạp | S: vài màn hình, không tích hợp. M: nhiều actor hoặc 1–2 tích hợp. L: nhiều hệ thống, AI, dữ liệu chuyên môn, quy định pháp lý |
| Rủi ro | dữ liệu cá nhân, tiền, sức khỏe, pháp lý, trẻ em, nội dung văn hóa hoặc tôn giáo, phụ thuộc bên thứ ba |

## Bước 3 – Trích xuất

Tìm trong yêu cầu và tài liệu: actor, mục tiêu, user flow, dữ liệu nhập và xuất, quy tắc nghiệp vụ, ràng buộc kỹ thuật, quyết định khách đã chốt.

**Nhận diện lõi tất định.** Đánh dấu "không dùng LLM" cho mọi thứ có đáp án đúng duy nhất:
- Tiền: giá, thuế, chiết khấu, hoa hồng, số dư.
- Thời gian: lịch, khung giờ trống, hạn chót, múi giờ.
- Ngẫu nhiên có luật: gieo quẻ, bốc thăm, quay số (dùng CSPRNG, backend quyết định).
- Quy tắc: phân quyền, trạng thái đơn hàng, máy trạng thái, kiểm tra hợp lệ.
- Tra cứu: ánh xạ bảng (64 quẻ, mã bưu chính, bảng giá).

LLM chỉ làm phần cần ngôn ngữ: phân loại ý định, tóm tắt, diễn giải, viết lời thoại, và luôn dựa trên dữ liệu backend đưa vào.

**Nhận diện dữ liệu chuyên môn.** Nội dung mà sai sẽ gây hại hoặc mất uy tín (luật, y khoa, văn hóa, kinh điển, tài chính) cần kho tri thức có nguồn, không để LLM tự nhớ.

## Bước 4 – Tìm khoảng trống

Với mỗi khoảng trống, ghi loại (thiếu, mâu thuẫn, mơ hồ) và mức ảnh hưởng (cao, trung bình, thấp). Câu hỏi kiểm tra nhanh:
- Ai dùng, có đăng nhập không, có vai trò quản trị không?
- Dữ liệu cá nhân nào được lưu, lưu bao lâu?
- Có thanh toán không? Có tích hợp bên thứ ba không, đã có tài khoản chưa?
- Quy mô: bao nhiêu người dùng, bao nhiêu chi nhánh, ngôn ngữ nào?
- Đã có repository, stack hay hệ thống cũ chưa?
- Hai yêu cầu nào mâu thuẫn nhau?

## Bước 5 – Câu hỏi làm rõ

Quy tắc:
- Tối đa 5 câu. Chỉ hỏi điều làm thay đổi kiến trúc, phạm vi hoặc chi phí.
- Mỗi câu có phương án mặc định, để người dùng chỉ cần chọn.
- Không hỏi điều yêu cầu đã trả lời. Không hỏi sở thích nhỏ (màu sắc, tên nút).

| Trượt | Đạt |
| --- | --- |
| "Anh muốn dùng công nghệ gì?" | "Đặt lịch có cần khách tạo tài khoản không? Mặc định: không, chỉ cần số điện thoại." |
| "Hệ thống cần những tính năng gì?" | "Khách được hủy lịch trước bao lâu? Mặc định: trước 2 giờ." |

Nếu dùng công cụ AskUserQuestion, mỗi câu là một câu hỏi; phương án mặc định là lựa chọn đầu tiên, ghi "(mặc định)".

## Bước 6 – Chốt quyết định

Lập bảng quyết định cho mọi hạng mục thiết kế cần (stack, lưu trữ, xác thực, triển khai, phạm vi MVP):
- Khách đã nói hoặc vừa trả lời → Nguồn: "Khách nêu".
- Khách không trả lời hoặc chưa nói → chọn phương án đơn giản, phổ biến, vừa MVP → Nguồn: "[INFERRED]".
- Không thể chọn thay khách (ví dụ cần tài khoản Zalo OA, cần giấy phép) → ghi [OPEN] ở mục 0, và đưa vào danh sách BLOCKED ở mục 15.

Ưu tiên stack khách nêu hoặc repository đang dùng. Khi phải tự chọn, nói lý do trong một câu.
