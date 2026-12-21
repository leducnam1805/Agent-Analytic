# Template kịch bản phát triển

Kịch bản luôn theo đúng khung dưới đây, đủ 17 tiêu đề cấp 2 từ "## 0." đến "## 16.". Phần trong ngoặc là hướng dẫn điền, không chép vào kịch bản.

# MASTER PROMPT – <TÊN DỰ ÁN> – <TÍNH NĂNG/PHẠM VI> – V<x.y>

## 0. TÓM TẮT PHÂN TÍCH
(Dành cho người duyệt, không gửi cho coding agent.)
- Yêu cầu gốc: trích nguyên văn trong khối trích dẫn (>).
- Loại dự án / nền tảng / độ phức tạp S-M-L / rủi ro.
- Giả định đã đưa ra: mỗi dòng bắt đầu bằng [INFERRED]. Nếu không có, ghi "Không có giả định".
- Câu hỏi còn mở: mỗi dòng bắt đầu bằng [OPEN]. Nếu không có, ghi "Không có câu hỏi mở".
- Câu hỏi đã hỏi khách và câu trả lời.

## 1. VAI TRÒ CỦA BẠN
Vai trò chuyên môn phù hợp loại dự án; danh sách nhiệm vụ đánh số; điều cấm (bỏ qua discovery, giả định repo trống, ghi đè tính năng đang chạy khi chưa hiểu tác động).

## 2. BỐI CẢNH SẢN PHẨM
Sản phẩm, người dùng mục tiêu, vấn đề giải quyết; thương hiệu, giọng điệu (nếu khách nêu); giới hạn đạo đức, pháp lý, tuyên bố miễn trừ.

## 3. CÁC QUYẾT ĐỊNH ĐÃ CHỐT
Bảng markdown: | Hạng mục | Quyết định | Nguồn |. Nguồn là "Khách nêu" hoặc "[INFERRED]".

## 4. NGHIỆP VỤ NGƯỜI DÙNG
Actor; user flow từng bước; dữ liệu nhập và quy tắc hợp lệ; kết quả người dùng nhận được.

## 5. LÕI NGHIỆP VỤ TẤT ĐỊNH
Thuật toán, công thức, quy tắc tính KHÔNG dùng LLM; bảng quy tắc; trường hợp biên; danh sách test bắt buộc.

## 6. DỮ LIỆU TRI THỨC & NGUỒN
Nhóm dữ liệu; metadata nguồn; quy trình import, validate, version; phần chưa có nguồn đánh dấu UNVERIFIED, không tự điền.

## 7. THIẾT KẾ AI AGENT
Nếu có AI: orchestrator và module, máy trạng thái, schema input/output (JSON mẫu), phong cách, nội dung cấm, truy vết prompt và nguồn. Nếu không có AI: "Không áp dụng: <lý do>".

## 8. DATABASE DESIGN
Bảng tối thiểu, khóa, ràng buộc, idempotency, phân biệt dữ liệu phiên và dữ liệu lâu dài, retention, xóa dữ liệu cá nhân.

## 9. API DESIGN
Endpoint có version, schema request/response, mã lỗi thống nhất, xác thực, rate limit, OpenAPI, integration test.

## 10. TRẢI NGHIỆM / GIAO DIỆN
Trạng thái UI, sự kiện backend trả về, fallback, responsive, loading/error.

## 11. KIẾN TRÚC REPOSITORY ĐỀ XUẤT
Cây thư mục tham khảo; nói rõ ưu tiên cấu trúc hiện có nếu phù hợp.

## 12. QUY TRÌNH THỰC HIỆN THEO PHASE
- PHASE 0 – REPOSITORY DISCOVERY: tạo design/REPOSITORY-AUDIT.md, phân loại VERIFIED / INFERRED / NOT FOUND / CONFLICT.
- PHASE 1..N: mục tiêu, việc làm, file đầu ra, điều kiện để sang phase sau.

## 13. NGUYÊN TẮC KỸ THUẬT BẮT BUỘC
Danh sách đánh số.

## 14. TIÊU CHÍ HOÀN THÀNH
Gạch đầu dòng, mỗi tiêu chí chạy hoặc đo được.

## 15. CÁCH LÀM VIỆC VỚI TÔI
Quy tắc làm việc; danh sách BLOCKED; ADR khi đổi kiến trúc lớn; lưu tiến độ vào design/IMPLEMENTATION-STATUS.md (phase hiện tại, việc đã xong, file đã tạo/sửa, test đã chạy và kết quả, việc còn lại, blockers, bước tiếp theo).

## 16. NHIỆM VỤ BẮT ĐẦU NGAY BÂY GIỜ
Bắt đầu với PHASE 0; mục tiêu cuối cùng trong một câu.
