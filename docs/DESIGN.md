# Thiết kế

Tài liệu thiết kế đầy đủ (mục tiêu, cấu trúc rút từ bản mẫu Ông Đồ AI, sơ đồ pipeline, template, tiêu chí, system prompt):
https://claude.ai/artifact/3Ak6KDzjnM73WpLMZpuGbY

## Quyết định chính

| Hạng mục | Quyết định | Lý do |
| --- | --- | --- |
| Kiểu hệ thống | Workflow do code điều khiển, không phải agent tự chọn công cụ | Các bước cố định; dễ test và truy vết |
| Model | `claude-opus-5-5`, adaptive thinking, effort `high` | Phân tích và viết đặc tả dài cần suy luận tốt |
| Đầu ra phân tích | Structured output (Pydantic `RequirementAnalysis`) | Không phải đoán định dạng; kiểm tra được bằng code |
| Đầu ra kịch bản | Markdown, streaming | Dài; tránh timeout |
| Tự kiểm | Bộ kiểm tất định + Claude chấm 10 tiêu chí, tối đa 2 lần sửa | Phần đo được thì đo bằng code |
| Hỏi lại | Tối đa 5 câu, có mặc định | Không chặn khi khách vắng mặt |
| Fallback | `fallbacks: "default"` phía server | Một lần từ chối nhầm không làm hỏng cả lượt chạy |
