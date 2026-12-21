# input

Đặt file yêu cầu của khách hàng vào đây (Markdown hoặc văn bản thường), mỗi yêu cầu một file. Tài liệu đi kèm (brief, biên bản họp) đặt cùng thư mục, đặt tên cùng tiền tố, ví dụ `tiem-toc.md` và `tiem-toc-bien-ban.md`.

Sau đó trong Claude Code gõ:

```
/phan-tich-yeu-cau-kich-ban input/tiem-toc.md
```

Gõ `/phan-tich-yeu-cau-kich-ban` không kèm gì thì skill liệt kê các file trong thư mục này và hỏi muốn phân tích file nào.

Ba file mẫu có sẵn:
- `tiem-toc.md`: ý tưởng ngắn → skill tạo kịch bản `SCENARIO`.
- `ong-do-ai.md`: yêu cầu dài, có AI và dữ liệu chuyên môn → `SCENARIO`.
- `quan-ly-kho.md`: tài liệu spec có mục đánh số, cố ý chứa yêu cầu mơ hồ và mâu thuẫn → skill tạo cả quy trình phát triển `PROCESS` và `SCENARIO`.
