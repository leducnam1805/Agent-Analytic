# Agent Analytic

Skill cho Claude Code, viết hoàn toàn bằng lời. Skill nhận yêu cầu của khách hàng và tạo ra:

- **Quy trình phát triển** (`PROCESS-<slug>.md`), khi đầu vào là tài liệu REQ/spec: 10 giai đoạn từ tiếp nhận REQ, làm rõ, đặc tả, thiết kế, lập kế hoạch, phát triển, kiểm thử, triển khai, bàn giao đến bảo trì. Mỗi giai đoạn có hoạt động, vai trò, đầu vào, đầu ra và cổng hoàn thành, gắn với từng yêu cầu. Kèm danh sách yêu cầu đã chuẩn hóa (REQ-ID), câu hỏi gửi khách (Q-ID), ma trận truy vết, RACI, quản lý thay đổi và rủi ro.
- **Kịch bản phát triển** (`SCENARIO-<slug>.md`): master prompt chia phase (mục 0–16) mà AI coding agent hoặc đội kỹ sư có thể triển khai ngay.

Claude Code tự làm cả quy trình: đọc yêu cầu và repository, nhận biết đầu vào là ý tưởng ngắn hay spec, hỏi tối đa 5 câu làm rõ, chốt quyết định, viết tài liệu ra `output/`, rồi tự chấm và sửa theo bộ tiêu chí.

## Cấu trúc

```
.claude/skills/phan-tich-yeu-cau-kich-ban/
├── SKILL.md                    # vai trò, quy trình 8 bước, nguyên tắc
└── references/
    ├── analysis-guide.md       # bước 2–6: phân loại, lõi tất định, câu hỏi làm rõ; tách REQ-ID khi đầu vào là spec
    ├── process-template.md     # bước 7a: khung quy trình phát triển 10 giai đoạn
    ├── template.md             # bước 7b: khung kịch bản 17 mục
    ├── example.md              # ví dụ mẫu (tiệm tóc đặt lịch)
    └── criteria.md             # bước 8: tiêu chí tự kiểm (A, B cho kịch bản; C cho quy trình)
input/                          # đặt file yêu cầu hoặc spec của khách hàng vào đây (có 3 file mẫu)
output/                         # skill ghi PROCESS-<slug>.md và SCENARIO-<slug>.md vào đây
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

Với tài liệu spec, ví dụ `/phan-tich-yeu-cau-kich-ban input/quan-ly-kho.md`, kết quả là `output/PROCESS-quan-ly-kho.md` và `output/SCENARIO-quan-ly-kho.md`. Với ý tưởng ngắn, chỉ có file `SCENARIO`. Skill chỉ ghi file, không tự commit. Sau đó bạn đưa file này cho Claude Code (hoặc coding agent khác) ở repository sản phẩm để triển khai theo từng phase.

## Chỉnh skill

- Muốn đổi khung kịch bản: sửa `references/template.md`.
- Muốn đổi các giai đoạn của quy trình: sửa `references/process-template.md`.
- Muốn chặt hoặc nới tiêu chí: sửa `references/criteria.md`.
- Muốn thêm ví dụ cho một loại dự án: thêm file vào `references/` và thêm một dòng vào bảng "File tham chiếu" trong `SKILL.md`.

## Lịch sử

Bản đầu (commit `8825fc1`) là chương trình Python gọi Claude API. Bản này thay bằng skill viết bằng lời; mã Python vẫn còn trong lịch sử git nếu cần chạy tự động.
