<!-- prompt-version: criteria@1 -->
1. Mọi quyết định có nhãn nguồn: khách nêu, [INFERRED], hoặc [OPEN].
2. Không bịa yêu cầu: tính năng khách chưa nói chỉ nằm ở "Đề xuất mở rộng", không ở phạm vi chính.
3. Phần tất định (tính tiền, tính điểm, phân quyền, thuật toán nghiệp vụ) ghi rõ "không dùng LLM" và có yêu cầu test đầy đủ.
4. Nội dung chuyên môn (luật, y khoa, văn hóa, tài chính) yêu cầu metadata nguồn; chỗ trống ghi UNVERIFIED.
5. Phase 0 luôn là Repository Discovery, không giả định repo trống.
6. Mỗi phase có file hoặc artefact đầu ra và điều kiện sang phase sau.
7. Tiêu chí hoàn thành chạy hoặc đo được, không chung chung.
8. Có ít nhất một ví dụ input/output hoặc schema JSON ở chỗ dễ hiểu sai.
9. Nêu dữ liệu cá nhân nào được lưu, khi nào xóa, nội dung nào AI không được tạo.
10. Vừa sức MVP: không multi-agent, microservice hay abstraction thừa khi không cần.
