# Thiết kế

Tài liệu thiết kế đầy đủ (cấu trúc rút từ bản mẫu Ông Đồ AI, sơ đồ pipeline, template, tiêu chí):
https://claude.ai/artifact/3Ak6KDzjnM73WpLMZpuGbY

## Quyết định chính

| Hạng mục | Quyết định | Lý do |
| --- | --- | --- |
| Hình thức | Skill viết bằng lời cho Claude Code | Claude Code đã có sẵn khả năng đọc repo, hỏi người dùng, ghi file; không cần viết chương trình riêng |
| Cấu trúc skill | SKILL.md ngắn + file tham chiếu đọc theo bước | Chỉ nạp nội dung khi cần, SKILL.md dễ đọc và dễ sửa |
| Hỏi lại | Tối đa 5 câu, có mặc định, hỏi một lượt | Không chặn khi khách vắng mặt; mọi giả định được ghi [INFERRED] |
| Đầu vào | Thư mục `input/`, mỗi yêu cầu một file; tài liệu kèm theo cùng tiền tố | Dễ quản lý nhiều yêu cầu, chạy lại được |
| Đầu ra | `output/SCENARIO-<slug>.md`, không ghi đè | Giữ lịch sử các phiên bản kịch bản |
| Tự kiểm | Lớp A (hình thức) + lớp B (nội dung), tối đa 2 vòng sửa | Bắt lỗi thiếu mục và lỗi bịa yêu cầu trước khi giao |
