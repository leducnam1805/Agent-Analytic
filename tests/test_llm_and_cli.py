from types import SimpleNamespace

import pytest

from agent_analytic import cli, promptlib
from agent_analytic.llm import FALLBACK_BETA, ClaudeLLM, LLMError
from agent_analytic.models import RequirementAnalysis

from conftest import REQUEST, FakeLLM, make_analysis, make_scenario


class FakeStream:
    def __init__(self, message):
        self.message = message

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def get_final_message(self):
        return self.message


class FakeMessages:
    def __init__(self, parse_response=None, stream_response=None):
        self.parse_response = parse_response
        self.stream_response = stream_response
        self.kwargs = {}

    def parse(self, **kwargs):
        self.kwargs["parse"] = kwargs
        return self.parse_response

    def stream(self, **kwargs):
        self.kwargs["stream"] = kwargs
        return FakeStream(self.stream_response)


def client_with(messages):
    return SimpleNamespace(beta=SimpleNamespace(messages=messages))


def test_parse_request_shape():
    analysis = make_analysis()
    messages = FakeMessages(parse_response=SimpleNamespace(stop_reason="end_turn", parsed_output=analysis))
    llm = ClaudeLLM(client=client_with(messages))
    assert llm.parse("sys", "user", RequirementAnalysis) is analysis
    kw = messages.kwargs["parse"]
    assert kw["model"] == "claude-opus-5-5"
    assert kw["output_format"] is RequirementAnalysis
    assert kw["thinking"] == {"type": "adaptive"}
    assert kw["output_config"] == {"effort": "high"}
    assert kw["betas"] == [FALLBACK_BETA] and kw["fallbacks"] == "default"
    assert kw["system"][0]["cache_control"] == {"type": "ephemeral"}


def test_text_joins_text_blocks_only():
    message = SimpleNamespace(
        stop_reason="end_turn",
        content=[SimpleNamespace(type="thinking", thinking=""), SimpleNamespace(type="text", text="# A\n")],
    )
    messages = FakeMessages(stream_response=message)
    assert ClaudeLLM(client=client_with(messages)).text("s", "u") == "# A"
    assert messages.kwargs["stream"]["max_tokens"] == 64000


@pytest.mark.parametrize("reason", ["refusal", "max_tokens"])
def test_bad_stop_reasons_raise(reason):
    message = SimpleNamespace(stop_reason=reason, stop_details=None, content=[])
    with pytest.raises(LLMError):
        ClaudeLLM(client=client_with(FakeMessages(stream_response=message))).text("s", "u")


def test_missing_parsed_output_raises():
    messages = FakeMessages(parse_response=SimpleNamespace(stop_reason="end_turn", parsed_output=None))
    with pytest.raises(LLMError):
        ClaudeLLM(client=client_with(messages)).parse("s", "u", RequirementAnalysis)


def test_render_rejects_missing_variables():
    with pytest.raises(KeyError):
        promptlib.render("analyze", request="x")


def test_every_prompt_has_version():
    assert all(v.startswith(f"{name}@") for name, v in promptlib.versions().items())


def test_safe_slug():
    assert cli.safe_slug("Tiem Toc/Dat lich!") == "tiem-toc-dat-lich"
    assert cli.safe_slug("../../etc") == "etc"
    assert cli.safe_slug("!!!") == "du-an"


def test_cli_end_to_end(tmp_path, monkeypatch):
    fake = FakeLLM(make_analysis(), [make_scenario()])
    monkeypatch.setattr(cli, "ClaudeLLM", lambda **kw: fake)
    req = tmp_path / "req.txt"
    req.write_text(REQUEST, "utf-8")
    answers = tmp_path / "answers.json"
    answers.write_text('{"1": "Không cần tài khoản"}', "utf-8")
    out = tmp_path / "out"
    code = cli.main(["analyze", "-i", str(req), "--answers", str(answers), "-o", str(out)])
    assert code == 0
    scenario = out / "SCENARIO-tiem-toc-dat-lich.md"
    assert scenario.read_text("utf-8").startswith("# MASTER PROMPT")
    trace = (out / "analysis-tiem-toc-dat-lich.json").read_text("utf-8")
    assert "Không cần tài khoản" in trace


def test_cli_returns_2_when_checks_fail(tmp_path, monkeypatch):
    fake = FakeLLM(make_analysis(), [make_scenario(drop=12)] * 3)
    monkeypatch.setattr(cli, "ClaudeLLM", lambda **kw: fake)
    req = tmp_path / "req.txt"
    req.write_text(REQUEST, "utf-8")
    assert cli.main(["analyze", "-i", str(req), "--non-interactive", "-o", str(tmp_path / "o")]) == 2
