# Tiêu chí tự kiểm

Chấm trước khi giao. Lớp A kiểm hình thức kịch bản, đọc lướt là thấy. Lớp B kiểm nội dung kịch bản, cần đọc kỹ và đối chiếu với yêu cầu gốc. Lớp C (cuối file) kiểm tài liệu quy trình, chỉ dùng khi đầu vào là spec. Mục nào trượt thì sửa ngay trong file, rồi chấm lại. Tối đa 2 vòng sửa; sau đó còn trượt thì báo rõ cho người dùng.

## Lớp A – Hình thức

| # | Kiểm tra | Đạt khi |
| --- | --- | --- |
| A1 | Đủ mục | Có đủ 17 tiêu đề `## 0.` đến `## 16.`, đúng thứ tự, không trùng |
| A2 | Không mục rỗng | Mục nào cũng có nội dung; mục không áp dụng ghi "Không áp dụng: <lý do>" |
| A3 | Trích yêu cầu gốc | Mục 0 có yêu cầu gốc nguyên văn trong khối `>` |
| A4 | Nhãn giả định | Mục 0 có các dòng `[INFERRED]`, hoặc dòng "Không có giả định" |
| A5 | Nhãn câu mở | Mục 0 có các dòng `[OPEN]`, hoặc dòng "Không có câu hỏi mở" |
| A6 | Bảng quyết định | Mục 3 là bảng markdown có cột Nguồn |
| A7 | Phase 0 | Mục 12 có PHASE 0, tạo `design/REPOSITORY-AUDIT.md`, đủ 4 nhãn VERIFIED / INFERRED / NOT FOUND / CONFLICT |
| A8 | Tiêu chí hoàn thành | Mục 14 có ít nhất 3 gạch đầu dòng |
| A9 | File tiến độ | Mục 15 yêu cầu lưu tiến độ vào `design/IMPLEMENTATION-STATUS.md` |

## Lớp B – Nội dung

**B1. Mọi quyết định có nguồn.** Mỗi dòng ở mục 3 ghi "Khách nêu" hoặc "[INFERRED]". Hạng mục chưa chốt nằm ở mục 0 với nhãn [OPEN].

**B2. Không bịa yêu cầu.** Đối chiếu từng tính năng ở mục 4 với yêu cầu gốc. Tính năng khách không nói chuyển sang một mục con "Đề xuất mở rộng (ngoài phạm vi MVP)".
- Trượt: khách nói "đặt lịch online", kịch bản thêm "thanh toán VNPay" vào user flow chính.
- Đạt: "Đề xuất mở rộng: thanh toán đặt cọc online. Khách chưa yêu cầu."

**B3. Tách phần tất định khỏi LLM.** Mọi phép tính, thuật toán, phân quyền, ngẫu nhiên đều ghi "không dùng LLM" và có danh sách test, gồm cả trường hợp biên.
- Trượt: "AI sẽ tính khung giờ trống phù hợp."
- Đạt: "Module `slot_engine` tính khung giờ trống, không dùng LLM. Test: thợ nghỉ cả ngày, hai lịch chạm mép giờ, đặt đồng thời cùng một slot."

**B4. Dữ liệu chuyên môn có nguồn.** Nội dung luật, y khoa, văn hóa, tài chính hoặc tôn giáo phải có metadata nguồn: tên tài liệu, tác giả, ấn bản, năm, trang hoặc URL, quyền sử dụng, trạng thái xác minh. Chỗ chưa có nguồn ghi UNVERIFIED và nói ai bổ sung.

**B5. Phase 0 là discovery.** Không phase nào viết code trước khi audit repository xong. Không giả định repository trống.

**B6. Mỗi phase có đầu ra.** Mỗi phase nêu tên file hoặc artefact cụ thể và điều kiện để sang phase sau.

**B7. Tiêu chí hoàn thành đo được.**
- Trượt: "Hệ thống chạy ổn định, giao diện đẹp."
- Đạt: "Hai request đặt cùng một slot gần như đồng thời chỉ có một request thành công (integration test)."

**B8. Có ví dụ ở chỗ dễ hiểu sai.** Ít nhất một ví dụ input/output, schema JSON hoặc bảng quy tắc cho phần phân loại, API hoặc trạng thái.

**B9. Quyền riêng tư và an toàn.** Nêu dữ liệu cá nhân nào được lưu, lưu bao lâu, xóa thế nào, cần đồng ý gì. Nếu có AI, nêu nội dung AI không được tạo.

**B10. Vừa sức MVP.** Không multi-agent, microservice, message queue hay abstraction khi một module đơn giản đủ dùng. Nếu đề xuất thứ phức tạp, ghi lý do.

## Báo cáo sau khi chấm

Cuối lượt, báo cho người dùng ngắn gọn:
- Số giả định [INFERRED] và số câu còn mở [OPEN].
- Tiêu chí nào từng trượt và đã sửa ra sao.
- Tiêu chí nào vẫn trượt sau 2 vòng sửa, nếu có.

## Lớp C – Tài liệu quy trình (khi có PROCESS-<slug>.md)

| # | Kiểm tra | Đạt khi |
| --- | --- | --- |
| C1 | Đủ mục | Có đủ 11 tiêu đề `## 0.` đến `## 10.` |
| C2 | Phủ hết spec | Mọi câu yêu cầu trong spec đều có REQ-ID; đếm lại số mục chức năng trong spec để đối chiếu |
| C3 | Có nguồn | Mỗi REQ-ID ghi mục hoặc trang trong spec |
| C4 | Không bịa yêu cầu | Không có REQ-ID nào thiếu nguồn trong spec; điều spec bỏ sót nằm ở Q-ID, không ở danh sách yêu cầu |
| C5 | Bắt được vấn đề | Mọi yêu cầu mơ hồ, mâu thuẫn hoặc không đo được đều có Q-ID |
| C6 | Giai đoạn cụ thể | Mỗi giai đoạn có đầu ra tên cụ thể và cổng hoàn thành đo được, nhắc REQ-ID khi liên quan |
| C7 | Truy vết | Mọi yêu cầu Must và Should có dòng trong ma trận truy vết |
| C8 | Không bịa con số | Không có số ngày công, chi phí hay ngày cụ thể mà spec không nêu |
| C9 | Rủi ro gắn nguồn | Mỗi rủi ro trỏ tới REQ-ID hoặc Q-ID |
