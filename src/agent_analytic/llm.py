"""Lớp gọi Claude. Pipeline chỉ phụ thuộc vào giao diện LLM, nên test dùng client giả."""

from __future__ import annotations

from typing import Protocol, TypeVar

from pydantic import BaseModel

T = TypeVar("T", bound=BaseModel)

DEFAULT_MODEL = "claude-opus-5-5"
FALLBACK_BETA = "server-side-fallback-2026-07-01"


class LLMError(RuntimeError):
    pass


class LLM(Protocol):
    def parse(self, system: str, user: str, schema: type[T]) -> T: ...

    def text(self, system: str, user: str) -> str: ...


class ClaudeLLM:
    """Gọi Claude Messages API.

    - parse(): structured output, kết quả được Pydantic kiểm tra.
    - text(): streaming cho đầu ra dài (kịch bản), tránh timeout.
    - Bật server-side fallback ("default") để một lần từ chối nhầm không làm hỏng cả lượt chạy.
    """

    def __init__(self, model: str = DEFAULT_MODEL, effort: str = "high", client=None):
        if client is None:
            import anthropic

            client = anthropic.Anthropic()
        self._client = client
        self.model = model
        self.effort = effort

    def _common(self, system: str) -> dict:
        return {
            "model": self.model,
            # System prompt giống nhau qua mọi bước, nên đánh dấu cache để các lượt sau rẻ hơn.
            "system": [{"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}],
            "thinking": {"type": "adaptive"},
            "betas": [FALLBACK_BETA],
            "fallbacks": "default",
        }

    @staticmethod
    def _check(response) -> None:
        if response.stop_reason == "refusal":
            details = getattr(response, "stop_details", None)
            category = getattr(details, "category", None) if details else None
            raise LLMError(f"Claude từ chối yêu cầu (category={category}).")
        if response.stop_reason == "max_tokens":
            raise LLMError("Đầu ra bị cắt vì chạm max_tokens.")

    def parse(self, system: str, user: str, schema: type[T]) -> T:
        response = self._client.beta.messages.parse(
            **self._common(system),
            max_tokens=16000,
            output_config={"effort": self.effort},
            output_format=schema,
            messages=[{"role": "user", "content": user}],
        )
        self._check(response)
        parsed = response.parsed_output
        if parsed is None:
            raise LLMError("Không đọc được đầu ra có cấu trúc.")
        return parsed

    def text(self, system: str, user: str) -> str:
        with self._client.beta.messages.stream(
            **self._common(system),
            max_tokens=64000,
            output_config={"effort": self.effort},
            messages=[{"role": "user", "content": user}],
        ) as stream:
            response = stream.get_final_message()
        self._check(response)
        return "".join(b.text for b in response.content if b.type == "text").strip()
