"""Schema có cấu trúc cho kết quả phân tích yêu cầu (bước 1–6 của pipeline)."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

MAX_QUESTIONS = 5

Impact = Literal["high", "medium", "low"]
Source = Literal["customer", "inferred", "open"]


class Decision(BaseModel):
    item: str = Field(description="Hạng mục, ví dụ Backend, Database, Phạm vi MVP")
    decision: str = Field(description="Quyết định cụ thể")
    source: Source = Field(
        description="customer = khách nêu; inferred = agent đề xuất; open = chưa chốt"
    )


class Gap(BaseModel):
    description: str
    kind: Literal["missing", "conflict", "ambiguous"]
    impact: Impact


class ClarifyingQuestion(BaseModel):
    question: str
    why: str = Field(description="Câu trả lời thay đổi kiến trúc, phạm vi hay chi phí thế nào")
    default_answer: str = Field(description="Phương án mặc định nếu khách không trả lời")
    impact: Impact
    decision_item: str = Field(description="Hạng mục quyết định mà câu hỏi này chốt")


class RequirementAnalysis(BaseModel):
    project_name: str
    slug: str = Field(description="kebab-case, chỉ a-z, 0-9 và dấu gạch ngang")
    project_type: str = Field(description="Ví dụ web app, mobile app, chatbot, hệ thống nội bộ")
    platforms: list[str]
    has_ai: bool
    domain: str
    complexity: Literal["S", "M", "L"]
    risks: list[str] = Field(description="Dữ liệu cá nhân, tiền, sức khỏe, pháp lý, văn hóa...")
    actors: list[str]
    goals: list[str]
    user_flows: list[str]
    business_rules: list[str]
    deterministic_core: list[str] = Field(
        description="Phần phải tính chính xác, không giao cho LLM (tính tiền, thuật toán, phân quyền)"
    )
    knowledge_needs: list[str] = Field(description="Dữ liệu chuyên môn cần nguồn tham chiếu")
    constraints: list[str]
    decisions: list[Decision]
    gaps: list[Gap]
    questions: list[ClarifyingQuestion]


class CriterionResult(BaseModel):
    id: int = Field(ge=1, le=10)
    passed: bool
    note: str = Field(description="Nếu trượt: chỗ nào trượt và cần sửa gì")


class CriteriaReport(BaseModel):
    results: list[CriterionResult]

    @property
    def failed(self) -> list[CriterionResult]:
        return [r for r in self.results if not r.passed]
