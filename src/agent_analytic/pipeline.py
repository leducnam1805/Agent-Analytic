"""Pipeline 8 bước: phân tích → làm rõ → chốt → sinh kịch bản → tự kiểm và sửa."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Callable

from . import promptlib
from .llm import LLM
from .models import MAX_QUESTIONS, ClarifyingQuestion, CriteriaReport, Decision, RequirementAnalysis
from .validator import Issue, validate

# Nhận danh sách câu hỏi, trả về {chỉ số câu: câu trả lời}. Câu không có trong dict dùng mặc định.
AnswerFn = Callable[[list[ClarifyingQuestion]], dict[int, str]]

_IMPACT_ORDER = {"high": 0, "medium": 1, "low": 2}


@dataclass
class ScenarioResult:
    analysis: RequirementAnalysis
    scenario: str
    answers: dict[int, str]
    issues: list[Issue] = field(default_factory=list)
    review: CriteriaReport | None = None
    revisions: int = 0
    prompt_versions: dict[str, str] = field(default_factory=dict)

    @property
    def inferred_count(self) -> int:
        return sum(1 for d in self.analysis.decisions if d.source == "inferred")

    @property
    def open_count(self) -> int:
        return sum(1 for d in self.analysis.decisions if d.source == "open")

    @property
    def passed(self) -> bool:
        return not self.issues and (self.review is None or not self.review.failed)


def limit_questions(questions: list[ClarifyingQuestion]) -> list[ClarifyingQuestion]:
    """Giữ tối đa MAX_QUESTIONS câu có ảnh hưởng cao nhất, hiển thị theo thứ tự gốc."""
    ranked = sorted(enumerate(questions), key=lambda p: (_IMPACT_ORDER[p[1].impact], p[0]))
    keep = sorted(i for i, _ in ranked[:MAX_QUESTIONS])
    return [questions[i] for i in keep]


def apply_answers(analysis: RequirementAnalysis, answers: dict[int, str]) -> RequirementAnalysis:
    """Bước 6: mỗi câu hỏi chốt một hạng mục. Có trả lời → customer; không → mặc định [INFERRED]."""
    decisions = [d.model_copy() for d in analysis.decisions]
    for index, question in enumerate(analysis.questions):
        answer = (answers.get(index) or "").strip()
        decided = Decision(
            item=question.decision_item,
            decision=answer or question.default_answer,
            source="customer" if answer else "inferred",
        )
        for i, existing in enumerate(decisions):
            if existing.item.strip().lower() == question.decision_item.strip().lower():
                decisions[i] = decided
                break
        else:
            decisions.append(decided)
    return analysis.model_copy(update={"decisions": decisions})


def _issues_text(issues: list[Issue], review: CriteriaReport | None) -> str:
    lines = [str(i) for i in issues]
    if review:
        lines += [f"[tiêu chí {r.id}] {r.note}" for r in review.failed]
    return "\n".join(f"- {line}" for line in lines)


def run(
    llm: LLM,
    request: str,
    context: str = "",
    answer_fn: AnswerFn | None = None,
    max_revisions: int = 2,
    llm_review: bool = True,
    on_step: Callable[[str], None] = lambda _: None,
) -> ScenarioResult:
    request = request.strip()
    if not request:
        raise ValueError("Yêu cầu trống.")
    system = promptlib.load("system")

    on_step("Bước 1–5: phân tích yêu cầu")
    analysis = llm.parse(
        system,
        promptlib.render("analyze", request=request, context=context.strip() or "(không có)"),
        RequirementAnalysis,
    )
    analysis = analysis.model_copy(update={"questions": limit_questions(analysis.questions)})

    answers: dict[int, str] = {}
    if analysis.questions and answer_fn is not None:
        on_step(f"Bước 5: hỏi {len(analysis.questions)} câu làm rõ")
        answers = {i: a for i, a in answer_fn(analysis.questions).items() if 0 <= i < len(analysis.questions)}

    on_step("Bước 6: chốt quyết định")
    analysis = apply_answers(analysis, answers)
    analysis_json = analysis.model_dump_json(indent=2)

    template = promptlib.load("template")
    criteria = promptlib.load("criteria")

    on_step("Bước 7: sinh kịch bản")
    scenario = llm.text(
        system,
        promptlib.render(
            "generate", template=template, criteria=criteria, request=request, analysis=analysis_json
        ),
    )

    revisions = 0
    while True:
        on_step("Bước 8: tự kiểm")
        issues = validate(scenario, request)
        review = None
        if llm_review:
            review = llm.parse(
                system,
                promptlib.render("review", criteria=criteria, request=request, scenario=scenario),
                CriteriaReport,
            )
        if (not issues and (review is None or not review.failed)) or revisions >= max_revisions:
            break
        revisions += 1
        on_step(f"Bước 8: sửa lần {revisions}")
        scenario = llm.text(
            system,
            promptlib.render(
                "revise",
                issues=_issues_text(issues, review),
                template=template,
                request=request,
                scenario=scenario,
            ),
        )

    return ScenarioResult(
        analysis=analysis,
        scenario=scenario,
        answers=answers,
        issues=issues,
        review=review,
        revisions=revisions,
        prompt_versions=promptlib.versions(),
    )


def result_to_json(result: ScenarioResult) -> str:
    """Bản ghi truy vết: phân tích, câu trả lời, kết quả kiểm, version prompt."""
    return json.dumps(
        {
            "analysis": result.analysis.model_dump(),
            "answers": {str(k): v for k, v in result.answers.items()},
            "validator_issues": [str(i) for i in result.issues],
            "review": result.review.model_dump() if result.review else None,
            "revisions": result.revisions,
            "passed": result.passed,
            "prompt_versions": result.prompt_versions,
        },
        ensure_ascii=False,
        indent=2,
    )
