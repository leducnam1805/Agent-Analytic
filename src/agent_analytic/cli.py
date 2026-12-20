"""Dòng lệnh: agent-analytic analyze -i yeu-cau.txt"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from .llm import DEFAULT_MODEL, ClaudeLLM, LLMError
from .models import ClarifyingQuestion
from .pipeline import AnswerFn, result_to_json, run

_SLUG_RE = re.compile(r"[^a-z0-9-]+")


def safe_slug(slug: str) -> str:
    cleaned = _SLUG_RE.sub("-", slug.lower()).strip("-")
    return re.sub(r"-{2,}", "-", cleaned) or "du-an"


def interactive_answers(questions: list[ClarifyingQuestion]) -> dict[int, str]:
    print("\nAgent cần làm rõ vài điểm. Nhấn Enter để dùng phương án mặc định.\n", file=sys.stderr)
    answers: dict[int, str] = {}
    for i, q in enumerate(questions):
        print(f"{i + 1}. {q.question}\n   (vì: {q.why})\n   Mặc định: {q.default_answer}", file=sys.stderr)
        try:
            answer = input("   Trả lời: ").strip()
        except EOFError:
            answer = ""
        if answer:
            answers[i] = answer
    return answers


def file_answers(path: Path) -> AnswerFn:
    """answers.json: {"1": "trả lời câu 1", ...} (đánh số từ 1 như khi hiển thị)."""
    raw = json.loads(path.read_text("utf-8"))
    parsed = {int(k) - 1: str(v) for k, v in raw.items()}
    return lambda _questions: parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agent-analytic", description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    analyze = sub.add_parser("analyze", help="Phân tích yêu cầu và sinh kịch bản phát triển")
    analyze.add_argument("-i", "--input", help="File yêu cầu (bỏ trống để đọc từ stdin)")
    analyze.add_argument("-c", "--context", action="append", default=[], help="Tài liệu kèm theo, lặp được")
    analyze.add_argument("-o", "--out", default="output", help="Thư mục ghi kết quả (mặc định: output)")
    mode = analyze.add_mutually_exclusive_group()
    mode.add_argument("--answers", help="File JSON trả lời câu hỏi làm rõ")
    mode.add_argument("--non-interactive", action="store_true", help="Không hỏi, dùng phương án mặc định")
    analyze.add_argument("--model", default=DEFAULT_MODEL)
    analyze.add_argument("--effort", default="high", choices=["low", "medium", "high", "xhigh", "max"])
    analyze.add_argument("--max-revisions", type=int, default=2)
    analyze.add_argument("--no-llm-review", action="store_true", help="Chỉ dùng bộ kiểm tất định ở bước 8")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    request = Path(args.input).read_text("utf-8") if args.input else sys.stdin.read()
    context = "\n\n".join(
        f'<document name="{Path(p).name}">\n{Path(p).read_text("utf-8")}\n</document>' for p in args.context
    )

    if args.answers:
        answer_fn: AnswerFn | None = file_answers(Path(args.answers))
    elif args.non_interactive or not sys.stdin.isatty() or not args.input:
        answer_fn = None
    else:
        answer_fn = interactive_answers

    try:
        result = run(
            ClaudeLLM(model=args.model, effort=args.effort),
            request,
            context=context,
            answer_fn=answer_fn,
            max_revisions=args.max_revisions,
            llm_review=not args.no_llm_review,
            on_step=lambda s: print(f"• {s}", file=sys.stderr),
        )
    except (LLMError, ValueError) as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        return 1

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    slug = safe_slug(result.analysis.slug)
    scenario_path = out / f"SCENARIO-{slug}.md"
    scenario_path.write_text(result.scenario + "\n", "utf-8")
    (out / f"analysis-{slug}.json").write_text(result_to_json(result) + "\n", "utf-8")

    print(f"\nĐã ghi {scenario_path}", file=sys.stderr)
    print(
        f"Giả định [INFERRED]: {result.inferred_count} · Còn mở [OPEN]: {result.open_count} · "
        f"Số lần sửa: {result.revisions} · Đạt tự kiểm: {'có' if result.passed else 'chưa'}",
        file=sys.stderr,
    )
    for issue in result.issues:
        print(f"  - {issue}", file=sys.stderr)
    if result.review:
        for r in result.review.failed:
            print(f"  - [tiêu chí {r.id}] {r.note}", file=sys.stderr)
    return 0 if result.passed else 2


if __name__ == "__main__":
    raise SystemExit(main())
