# Agent Analytic

Agent nhận một yêu cầu phần mềm thô của khách hàng và sinh ra **kịch bản phát triển**: một master prompt chia phase (mục 0–16) mà AI coding agent như Claude Code hoặc một đội kỹ sư có thể triển khai ngay.

Mẫu chuẩn chất lượng là master prompt "Ông Đồ AI – Xin chữ kết hợp luận quẻ Kinh Dịch". Tài liệu thiết kế: [docs/DESIGN.md](docs/DESIGN.md).

## Hai cách dùng

| Cách | Khi nào dùng | Cần gì |
| --- | --- | --- |
| Skill trong Claude Code | Phân tích tương tác, có repository để đọc | Mở repo này bằng Claude Code; skill nằm ở `.claude/skills/phan-tich-yeu-cau-kich-ban/` |
| CLI `agent-analytic` | Chạy tự động, tích hợp vào quy trình | Python 3.10+, tài khoản Claude API |

## Cài đặt CLI

```bash
python -m venv .venv && . .venv/bin/activate
pip install -e ".[dev]"
ant auth login        # hoặc đặt ANTHROPIC_API_KEY
```

## Chạy

```bash
# Hỏi tương tác tối đa 5 câu làm rõ (Enter = dùng mặc định)
agent-analytic analyze -i examples/tiem-toc/request.md

# Không hỏi, dùng phương án mặc định cho mọi câu
agent-analytic analyze -i examples/ong-do-ai/request.md --non-interactive

# Kèm tài liệu và câu trả lời có sẵn
agent-analytic analyze -i yeu-cau.md -c brief.md -c meeting-notes.md --answers answers.json
```

`answers.json` đánh số câu hỏi từ 1, ví dụ `{"1": "Không cần tài khoản khách"}`.

Kết quả ghi vào `output/`:

- `SCENARIO-<slug>.md`: kịch bản phát triển.
- `analysis-<slug>.json`: bản ghi truy vết gồm phân tích, câu trả lời, kết quả tự kiểm và version của từng prompt.

Mã thoát: `0` đạt tự kiểm, `2` vẫn còn lỗi sau số lần sửa tối đa, `1` lỗi chạy.

## Pipeline

1. Tiếp nhận → 2. Phân loại → 3. Trích xuất → 4. Tìm khoảng trống (một lần gọi Claude, structured output theo `RequirementAnalysis`).
5. Làm rõ: tối đa 5 câu, ưu tiên ảnh hưởng cao.
6. Chốt quyết định: câu được trả lời ghi nguồn "khách nêu", câu bỏ trống dùng mặc định và ghi `[INFERRED]`.
7. Sinh kịch bản theo `prompts/template.md` (streaming).
8. Tự kiểm: bộ kiểm tất định trong `validator.py` cộng với Claude chấm 10 tiêu chí; trượt thì sửa, tối đa 2 lần (`--max-revisions`).

## Cấu trúc

```
src/agent_analytic/
├── cli.py          # dòng lệnh
├── pipeline.py     # 8 bước
├── llm.py          # gọi Claude (claude-opus-5-5, adaptive thinking, fallback phía server)
├── validator.py    # kiểm tất định: đủ mục 0–16, nhãn [INFERRED]/[OPEN], PHASE 0, ...
├── models.py       # schema Pydantic
├── promptlib.py    # nạp prompt có version
└── prompts/        # system, template, criteria, analyze, generate, review, revise
tests/              # chạy không cần API key (dùng LLM giả)
```

Mỗi file prompt có dòng `<!-- prompt-version: tên@N -->`. Khi sửa prompt, tăng N để bản ghi truy vết phân biệt được.

## Test

```bash
pytest
```

## Giới hạn hiện tại

- Bộ kiểm tất định chỉ đo được phần hình thức (đủ mục, nhãn, PHASE 0, bảng quyết định). Các tiêu chí về nội dung (không bịa, tách phần tất định, vừa sức MVP) do Claude chấm nên có thể sai.
- Chưa có bộ đánh giá (eval) so kịch bản sinh ra với bản mẫu Ông Đồ AI; nên thêm bản gốc vào `examples/ong-do-ai/master-prompt.md` để so.
- Chưa có giao diện web hay Slack.
