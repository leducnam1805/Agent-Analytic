<!-- prompt-version: analyze@1 -->
Thực hiện bước 1–5 của pipeline cho yêu cầu dưới đây và trả về kết quả theo schema.

1. TIẾP NHẬN: đọc yêu cầu và mọi tài liệu kèm theo.
2. PHÂN LOẠI: loại sản phẩm, nền tảng, có AI hay không, miền nghiệp vụ, độ phức tạp S/M/L, rủi ro.
3. TRÍCH XUẤT: actor, mục tiêu, user flow, quy tắc nghiệp vụ, phần lõi tất định, nhu cầu dữ liệu chuyên môn, ràng buộc kỹ thuật, quyết định khách đã chốt (source = customer).
4. PHÁT HIỆN KHOẢNG TRỐNG: thiếu, mâu thuẫn, mơ hồ; xếp theo mức ảnh hưởng đến kiến trúc, phạm vi, chi phí.
5. LÀM RÕ: soạn tối đa 5 câu hỏi, chỉ những câu thay đổi kiến trúc, phạm vi hoặc chi phí. Mỗi câu kèm phương án mặc định hợp lý. Không hỏi điều yêu cầu đã trả lời.

Với các hạng mục khách chưa chốt nhưng cần cho thiết kế (stack, lưu trữ, xác thực...), thêm vào decisions với source = inferred và phương án đơn giản nhất vừa MVP. Hạng mục phụ thuộc vào câu hỏi làm rõ thì ghi source = open.

Chỉ ghi điều có trong yêu cầu hoặc suy luận có căn cứ. Không thêm tính năng khách không nói.

<request>
{request}
</request>

<context_documents>
{context}
</context_documents>
