from __future__ import annotations

import pytest

from agent_analytic.models import (
    ClarifyingQuestion,
    CriteriaReport,
    CriterionResult,
    Decision,
    Gap,
    RequirementAnalysis,
)

REQUEST = "Tiệm tóc của tôi muốn khách đặt lịch online, chọn thợ, nhận nhắc lịch qua Zalo."


def make_scenario(request: str = REQUEST, drop: int | None = None) -> str:
    bodies = {
        0: f"> {request}\n\n- Web đặt lịch, độ phức tạp M\n- [INFERRED] Một chi nhánh\n- [OPEN] Có cần tài khoản khách không?",
        3: "| Hạng mục | Quyết định | Nguồn |\n| --- | --- | --- |\n| Backend | FastAPI | [INFERRED] |",
        12: "- PHASE 0 – REPOSITORY DISCOVERY: tạo design/REPOSITORY-AUDIT.md, phân loại VERIFIED / INFERRED / NOT FOUND / CONFLICT.\n- PHASE 1: đặc tả.",
        14: "- Khách đặt được lịch\n- Không đặt trùng thợ cùng giờ (test)\n- Nhắc lịch gửi trước 24 giờ",
        15: "Lưu tiến độ vào design/IMPLEMENTATION-STATUS.md.",
    }
    parts = ["# MASTER PROMPT – Tiệm tóc – Đặt lịch – V1.0"]
    for n in range(17):
        if n == drop:
            continue
        parts.append(f"## {n}. MỤC {n}\n\n{bodies.get(n, f'Nội dung mục {n}.')}")
    return "\n\n".join(parts)


def make_analysis(questions: int = 2) -> RequirementAnalysis:
    impacts = ["low", "high", "medium", "high", "low", "medium", "high"]
    return RequirementAnalysis(
        project_name="Tiệm tóc",
        slug="Tiem Toc/Dat lich!",
        project_type="web app",
        platforms=["web"],
        has_ai=False,
        domain="dịch vụ làm đẹp",
        complexity="M",
        risks=["số điện thoại khách"],
        actors=["khách", "thợ", "chủ tiệm"],
        goals=["đặt lịch online"],
        user_flows=["chọn dịch vụ → chọn thợ → chọn giờ → xác nhận"],
        business_rules=["một thợ không nhận hai lịch trùng giờ"],
        deterministic_core=["tính khung giờ trống"],
        knowledge_needs=[],
        constraints=["nhắc lịch qua Zalo"],
        decisions=[
            Decision(item="Backend", decision="FastAPI", source="inferred"),
            Decision(item="Tài khoản khách", decision="chưa rõ", source="open"),
        ],
        gaps=[Gap(description="chưa rõ chính sách hủy lịch", kind="missing", impact="medium")],
        questions=[
            ClarifyingQuestion(
                question=f"Câu hỏi {i}",
                why="ảnh hưởng phạm vi",
                default_answer=f"mặc định {i}",
                impact=impacts[i],
                decision_item="Tài khoản khách" if i == 0 else f"Hạng mục {i}",
            )
            for i in range(questions)
        ],
    )


class FakeLLM:
    """Trả lời theo kịch bản định sẵn và ghi lại mọi lời gọi."""

    def __init__(self, analysis, scenarios, reviews=None):
        self.analysis = analysis
        self.scenarios = list(scenarios)
        self.reviews = list(reviews or [])
        self.calls: list[tuple[str, str]] = []

    def parse(self, system, user, schema):
        self.calls.append(("parse", user))
        if schema is RequirementAnalysis:
            return self.analysis
        if schema is CriteriaReport:
            return self.reviews.pop(0) if self.reviews else all_pass()
        raise AssertionError(schema)

    def text(self, system, user):
        self.calls.append(("text", user))
        return self.scenarios.pop(0)


def all_pass() -> CriteriaReport:
    return CriteriaReport(results=[CriterionResult(id=i, passed=True, note="") for i in range(1, 11)])


def one_fail(criterion: int = 2) -> CriteriaReport:
    return CriteriaReport(
        results=[
            CriterionResult(id=i, passed=i != criterion, note="thêm tính năng thanh toán khách không nói" if i == criterion else "")
            for i in range(1, 11)
        ]
    )


@pytest.fixture
def request_text() -> str:
    return REQUEST
