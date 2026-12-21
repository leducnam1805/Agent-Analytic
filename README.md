# Agent Analytic

Skill cho Claude Code, viết hoàn toàn bằng lời. Skill nhận một yêu cầu phần mềm thô của khách hàng và tạo ra **kịch bản phát triển**: một master prompt chia phase (mục 0–16) mà AI coding agent hoặc đội kỹ sư có thể triển khai ngay.

Claude Code tự làm cả quy trình: đọc yêu cầu và repository, hỏi tối đa 5 câu làm rõ, chốt quyết định, viết kịch bản ra file, rồi tự chấm và sửa theo bộ tiêu chí.

## Cấu trúc

```
.claude/skills/phan-tich-yeu-cau-kich-ban/
├── SKILL.md                    # vai trò, quy trình 8 bước, nguyên tắc
└── references/
    ├── analysis-guide.md       # bước 2–6: phân loại, lõi tất định, câu hỏi làm rõ, chốt quyết định
    ├── template.md             # bước 7: khung kịch bản 17 mục
    ├── example.md              # ví dụ mẫu (tiệm tóc đặt lịch)
    └── criteria.md             # bước 8: tiêu chí tự kiểm lớp A và lớp B
input/                          # đặt file yêu cầu của khách hàng vào đây (có 2 file mẫu)
output/                         # skill ghi kịch bản SCENARIO-<slug>.md vào đây
docs/DESIGN.md                  # thiết kế và quyết định
```

## Cài đặt

**Dùng trong repo này:** mở thư mục bằng Claude Code, skill tự được nạp.

**Dùng ở mọi dự án:** chép thư mục skill vào thư mục skill cá nhân.

```bash
# macOS / Linux
cp -r .claude/skills/phan-tich-yeu-cau-kich-ban ~/.claude/skills/

# Windows (PowerShell)
Copy-Item -Recurse .claude\skills\phan-tich-yeu-cau-kich-ban $HOME\.claude\skills\
```

## Cách dùng

Trong Claude Code, gọi skill rồi đưa yêu cầu:

```
/phan-tich-yeu-cau-kich-ban Tiệm tóc của tôi muốn khách đặt lịch online, chọn thợ, nhận nhắc lịch qua Zalo.
```

Hoặc đặt yêu cầu vào thư mục `input/` rồi chỉ tới file đó:

```
/phan-tich-yeu-cau-kich-ban input/ong-do-ai.md
```

Gõ lệnh không kèm gì thì skill liệt kê các file trong `input/` và hỏi chọn file nào.

Claude cũng tự dùng skill khi bạn nói kiểu "phân tích yêu cầu này và lên kịch bản phát triển".

Kết quả là file `output/SCENARIO-<slug>.md`. Sau đó bạn đưa file này cho Claude Code (hoặc coding agent khác) ở repository sản phẩm để triển khai theo từng phase.

## Chỉnh skill

- Muốn đổi khung kịch bản: sửa `references/template.md`.
- Muốn chặt hoặc nới tiêu chí: sửa `references/criteria.md`.
- Muốn thêm ví dụ cho một loại dự án: thêm file vào `references/` và thêm một dòng vào bảng "File tham chiếu" trong `SKILL.md`.

## Lịch sử

Bản đầu (commit `8825fc1`) là chương trình Python gọi Claude API. Bản này thay bằng skill viết bằng lời; mã Python vẫn còn trong lịch sử git nếu cần chạy tự động.
