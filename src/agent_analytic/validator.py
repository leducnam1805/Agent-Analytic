"""Kiểm tra tất định cho kịch bản đầu ra (phần đo được của bước 8, không cần LLM)."""

from __future__ import annotations

import re
from dataclasses import dataclass

SECTION_COUNT = 17  # mục 0 đến 16
_HEADING_RE = re.compile(r"^##\s+(\d{1,2})\.\s*(.*)$", re.MULTILINE)
_TABLE_ROW_RE = re.compile(r"^\s*\|.+\|\s*$", re.MULTILINE)
_TABLE_SEP_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", re.MULTILINE)
_BULLET_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\S", re.MULTILINE)
AUDIT_LABELS = ("VERIFIED", "INFERRED", "NOT FOUND", "CONFLICT")


@dataclass(frozen=True)
class Issue:
    code: str
    message: str

    def __str__(self) -> str:
        return f"[{self.code}] {self.message}"


def split_sections(markdown: str) -> dict[int, str]:
    """Trả về {số mục: nội dung} theo tiêu đề '## N.'; mục trùng số chỉ giữ lần đầu."""
    matches = list(_HEADING_RE.finditer(markdown))
    sections: dict[int, str] = {}
    for i, match in enumerate(matches):
        number = int(match.group(1))
        end = matches[i + 1].start() if i + 1 < len(matches) else len(markdown)
        sections.setdefault(number, markdown[match.end():end].strip())
    return sections


def _normalize(text: str) -> str:
    text = re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)
    return re.sub(r"\s+", " ", text).strip().lower()


def validate(markdown: str, request: str) -> list[Issue]:
    issues: list[Issue] = []
    numbers = [int(m.group(1)) for m in _HEADING_RE.finditer(markdown)]
    expected = list(range(SECTION_COUNT))

    missing = [n for n in expected if n not in numbers]
    if missing:
        issues.append(Issue("missing-sections", f"Thiếu tiêu đề mục: {missing}"))
    present = [n for n in numbers if n in expected]
    if present != sorted(set(present)):
        issues.append(Issue("section-order", "Các mục 0–16 bị trùng hoặc sai thứ tự."))

    sections = split_sections(markdown)
    empty = [n for n in expected if n in sections and not sections[n]]
    if empty:
        issues.append(Issue("empty-sections", f"Mục không có nội dung: {empty}"))

    summary = sections.get(0, "")
    if summary:
        snippet = _normalize(request)[:60]
        if snippet and snippet not in _normalize(summary):
            issues.append(Issue("request-not-quoted", "Mục 0 chưa trích nguyên văn yêu cầu gốc."))
        if "[INFERRED]" not in summary and "không có giả định" not in summary.lower():
            issues.append(
                Issue("no-assumption-labels", "Mục 0 thiếu giả định [INFERRED] hoặc dòng 'Không có giả định'.")
            )
        if "[OPEN]" not in summary and "không có câu hỏi mở" not in summary.lower():
            issues.append(
                Issue("no-open-labels", "Mục 0 thiếu câu hỏi [OPEN] hoặc dòng 'Không có câu hỏi mở'.")
            )

    decisions = sections.get(3, "")
    if decisions and not (_TABLE_ROW_RE.search(decisions) and _TABLE_SEP_RE.search(decisions)):
        issues.append(Issue("decisions-not-table", "Mục 3 phải là bảng markdown quyết định."))

    phases = sections.get(12, "")
    if phases:
        upper = phases.upper()
        if "PHASE 0" not in upper:
            issues.append(Issue("no-phase-0", "Mục 12 thiếu PHASE 0."))
        if "REPOSITORY-AUDIT" not in upper:
            issues.append(Issue("no-audit-file", "PHASE 0 phải tạo REPOSITORY-AUDIT.md."))
        absent = [label for label in AUDIT_LABELS if label not in upper]
        if absent:
            issues.append(Issue("no-audit-labels", f"PHASE 0 thiếu nhãn phân loại: {absent}"))

    done = sections.get(14, "")
    if done and len(_BULLET_RE.findall(done)) < 3:
        issues.append(Issue("weak-definition-of-done", "Mục 14 cần ít nhất 3 tiêu chí hoàn thành."))

    working = sections.get(15, "")
    if working and "IMPLEMENTATION-STATUS" not in working.upper():
        issues.append(Issue("no-status-file", "Mục 15 phải yêu cầu lưu tiến độ vào IMPLEMENTATION-STATUS.md."))

    return issues
