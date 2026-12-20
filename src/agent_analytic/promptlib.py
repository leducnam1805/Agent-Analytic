"""Nạp prompt có version từ thư mục prompts/ và điền biến an toàn."""

from __future__ import annotations

import re
from functools import cache
from importlib import resources

_VERSION_RE = re.compile(r"<!--\s*prompt-version:\s*([\w@.\-]+)\s*-->")
_VAR_RE = re.compile(r"\{(\w+)\}")

PROMPT_NAMES = ("system", "template", "criteria", "analyze", "generate", "review", "revise")


@cache
def load(name: str) -> str:
    """Trả về nội dung prompt, đã bỏ dòng ghi version."""
    if name not in PROMPT_NAMES:
        raise KeyError(f"Không có prompt tên {name!r}")
    raw = resources.files("agent_analytic").joinpath("prompts", f"{name}.md").read_text("utf-8")
    return _VERSION_RE.sub("", raw, count=1).strip()


@cache
def version(name: str) -> str:
    raw = resources.files("agent_analytic").joinpath("prompts", f"{name}.md").read_text("utf-8")
    match = _VERSION_RE.search(raw)
    if not match:
        raise ValueError(f"Prompt {name!r} thiếu dòng prompt-version")
    return match.group(1)


def versions() -> dict[str, str]:
    return {name: version(name) for name in PROMPT_NAMES}


def render(name: str, **values: str) -> str:
    """Điền {biến} trong một lượt, nên nội dung người dùng chứa dấu ngoặc nhọn không bị điền lại."""
    text = load(name)
    missing = set(_VAR_RE.findall(text)) - set(values)
    if missing:
        raise KeyError(f"Prompt {name!r} thiếu biến: {sorted(missing)}")
    return _VAR_RE.sub(lambda m: values[m.group(1)], text)
