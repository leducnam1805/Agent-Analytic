import json

import pytest

from agent_analytic import promptlib
from agent_analytic.models import MAX_QUESTIONS
from agent_analytic.pipeline import apply_answers, limit_questions, result_to_json, run

from conftest import REQUEST, FakeLLM, make_analysis, make_scenario, one_fail


def test_happy_path_no_revision():
    llm = FakeLLM(make_analysis(), [make_scenario()])
    result = run(llm, REQUEST, answer_fn=lambda qs: {0: "Không cần tài khoản"})
    assert result.passed
    assert result.revisions == 0
    assert [c[0] for c in llm.calls] == ["parse", "text", "parse"]
    account = next(d for d in result.analysis.decisions if d.item == "Tài khoản khách")
    assert (account.decision, account.source) == ("Không cần tài khoản", "customer")


def test_unanswered_question_uses_default_as_inferred():
    result = run(FakeLLM(make_analysis(), [make_scenario()]), REQUEST, answer_fn=None)
    decided = {d.item: d for d in result.analysis.decisions}
    assert decided["Tài khoản khách"].source == "inferred"
    assert decided["Tài khoản khách"].decision == "mặc định 0"
    assert decided["Hạng mục 1"].source == "inferred"
    assert result.open_count == 0


def test_questions_capped_at_five_by_impact():
    kept = limit_questions(make_analysis(questions=7).questions)
    assert len(kept) == MAX_QUESTIONS
    assert [q.question for q in kept] == ["Câu hỏi 1", "Câu hỏi 2", "Câu hỏi 3", "Câu hỏi 5", "Câu hỏi 6"]


def test_answer_fn_sees_at_most_five_questions():
    seen = []
    run(FakeLLM(make_analysis(questions=7), [make_scenario()]), REQUEST, answer_fn=lambda qs: seen.extend(qs) or {})
    assert len(seen) == MAX_QUESTIONS


def test_out_of_range_answers_ignored():
    result = run(FakeLLM(make_analysis(), [make_scenario()]), REQUEST, answer_fn=lambda qs: {9: "x", -1: "y"})
    assert result.answers == {}


def test_validator_failure_triggers_revision():
    llm = FakeLLM(make_analysis(), [make_scenario(drop=12), make_scenario()])
    result = run(llm, REQUEST)
    assert result.passed and result.revisions == 1
    revise_prompt = llm.calls[3][1]
    assert "missing-sections" in revise_prompt


def test_llm_review_failure_triggers_revision():
    llm = FakeLLM(make_analysis(), [make_scenario(), make_scenario()], reviews=[one_fail(2)])
    result = run(llm, REQUEST)
    assert result.passed and result.revisions == 1
    assert "tiêu chí 2" in llm.calls[3][1]


def test_revision_loop_stops_at_limit():
    llm = FakeLLM(make_analysis(), [make_scenario(drop=3)] * 3)
    result = run(llm, REQUEST, max_revisions=2)
    assert not result.passed
    assert result.revisions == 2
    assert {i.code for i in result.issues} == {"missing-sections"}


def test_no_llm_review_skips_review_calls():
    llm = FakeLLM(make_analysis(), [make_scenario()])
    run(llm, REQUEST, llm_review=False)
    assert [c[0] for c in llm.calls] == ["parse", "text"]


def test_empty_request_rejected():
    with pytest.raises(ValueError):
        run(FakeLLM(make_analysis(), []), "   ")


def test_request_with_braces_is_not_reformatted():
    tricky = 'Trả về JSON {"a": 1} và {template} nguyên văn'
    llm = FakeLLM(make_analysis(), [make_scenario(request=tricky)])
    run(llm, tricky)
    analyze_prompt = llm.calls[0][1]
    assert '{"a": 1}' in analyze_prompt and "{template}" in analyze_prompt


def test_apply_answers_does_not_mutate_input():
    analysis = make_analysis()
    apply_answers(analysis, {0: "có"})
    assert analysis.decisions[1].source == "open"


def test_trace_json_contains_versions():
    result = run(FakeLLM(make_analysis(), [make_scenario()]), REQUEST)
    data = json.loads(result_to_json(result))
    assert data["passed"] is True
    assert data["prompt_versions"] == promptlib.versions()
    assert data["prompt_versions"]["system"] == "system@1"
