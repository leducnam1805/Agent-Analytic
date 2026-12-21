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

## Khi đầu vào là tài liệu spec

Nhận biết: file dài, có mục lục hoặc các mục đánh số, liệt kê chức năng, phi chức năng, ràng buộc, thời hạn (REQ, spec, SRS, RFP, hồ sơ mời thầu). Khi đó làm thêm các việc sau trước bước 5.

**Tách yêu cầu thành REQ-ID.** Mỗi câu "hệ thống phải / cần / cho phép..." thành một dòng riêng. Câu chứa nhiều yêu cầu thì tách ra. Ghi nguồn là mục hoặc trang trong spec. Đánh mã FR-xx (chức năng), NFR-xx (phi chức năng), CON-xx (ràng buộc).

**Kiểm chất lượng từng yêu cầu.** Một yêu cầu tốt thì:

| Đặc tính | Dấu hiệu trượt | Cách xử lý |
| --- | --- | --- |
| Rõ ràng | "nhanh", "thân thiện", "dễ dùng", "linh hoạt" | Đề xuất con số đo được, ghi [INFERRED], đưa vào Q&A |
| Kiểm thử được | Không viết được test case | Đề xuất tiêu chí chấp nhận |
| Đầy đủ | Thiếu ai làm, khi nào, dữ liệu gì, lỗi thì sao | Đưa vào Q&A |
| Đơn nhất | Một câu nhiều yêu cầu | Tách REQ-ID |
| Nhất quán | Mâu thuẫn với yêu cầu khác | Đưa vào Q&A, loại "mâu thuẫn", nêu cả hai REQ-ID |
| Khả thi | Vượt thời hạn hoặc công nghệ hiện có | Đưa vào rủi ro, đề xuất phương án |

**Tìm phần spec bỏ sót.** Spec của khách thường thiếu: phân quyền và vai trò quản trị, xử lý lỗi, dữ liệu cũ cần migrate, sao lưu, nhật ký thao tác, bảo mật và dữ liệu cá nhân, môi trường triển khai, bảo hành. Ghi thành Q-ID, không tự thêm vào phạm vi.

**Hai loại câu hỏi.** Danh sách Q&A đầy đủ (mục 2 của tài liệu quy trình) gửi khách sau, không giới hạn số câu. Bước 5 của skill chỉ hỏi người dùng tối đa 5 câu chặn được việc viết tài liệu ngay bây giờ, ví dụ mô hình hợp đồng hay mục tiêu của tài liệu.
