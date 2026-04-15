"""
Tests for eval_harness_v1.py — Issue #1: Why "it looks good" is not an eval.

These tests demonstrate the exact failure modes of vibe-checking versus
structured evaluation on the same set of LLM outputs.
"""

import pytest
from eval_harness_v1 import (
    EvalCase,
    vibe_check,
    exact_match,
    contains_keywords,
    run_eval,
    EvalResult,
    EvalReport,
)


# --- EvalCase ---

def test_eval_case_stores_input_and_expected():
    case = EvalCase(input="What is 2+2?", expected="4")
    assert case.input == "What is 2+2?"
    assert case.expected == "4"


# --- vibe_check (the wrong way) ---

def test_vibe_check_passes_non_empty_response():
    assert vibe_check("The answer is 4.") is True


def test_vibe_check_fails_empty_response():
    assert vibe_check("") is False


def test_vibe_check_passes_wrong_but_confident_answer():
    # This is the core failure mode: vibe_check can't catch wrong answers
    assert vibe_check("The answer is definitely 5.") is True


# --- exact_match ---

def test_exact_match_passes_correct_answer():
    assert exact_match("4", "4") is True


def test_exact_match_fails_wrong_answer():
    assert exact_match("5", "4") is False


def test_exact_match_is_case_insensitive():
    assert exact_match("Paris", "paris") is True


def test_exact_match_strips_whitespace():
    assert exact_match("  4  ", "4") is True


def test_exact_match_fails_padded_wrong_answer():
    assert exact_match("The answer is 4", "4") is False


# --- contains_keywords ---

def test_contains_keywords_passes_when_all_keywords_present():
    assert contains_keywords("Paris is the capital of France", ["Paris", "capital"]) is True


def test_contains_keywords_fails_when_keyword_missing():
    assert contains_keywords("France is a country", ["Paris", "capital"]) is False


def test_contains_keywords_is_case_insensitive():
    assert contains_keywords("paris is the capital", ["Paris"]) is True


# --- EvalResult ---

def test_eval_result_stores_fields():
    result = EvalResult(
        input="What is 2+2?",
        expected="4",
        response="4",
        passed=True,
        metric="exact_match",
    )
    assert result.passed is True
    assert result.metric == "exact_match"


# --- run_eval ---

MOCK_CASES = [
    EvalCase(input="capital of France?", expected="Paris"),
    EvalCase(input="capital of Germany?", expected="Berlin"),
    EvalCase(input="capital of Japan?", expected="Tokyo"),
]

def mock_llm_perfect(prompt: str) -> str:
    answers = {
        "capital of France?": "Paris",
        "capital of Germany?": "Berlin",
        "capital of Japan?": "Tokyo",
    }
    return answers.get(prompt, "I don't know")

def mock_llm_one_wrong(prompt: str) -> str:
    answers = {
        "capital of France?": "Paris",
        "capital of Germany?": "Hamburg",  # wrong
        "capital of Japan?": "Tokyo",
    }
    return answers.get(prompt, "I don't know")

def mock_llm_vague(prompt: str) -> str:
    # Passes vibe_check (non-empty) but fails exact_match
    return "I believe the answer might be related to a major European city."


def test_run_eval_returns_eval_report():
    report = run_eval(MOCK_CASES, mock_llm_perfect, exact_match)
    assert isinstance(report, EvalReport)


def test_run_eval_perfect_llm_has_100_pass_rate(capsys):
    report = run_eval(MOCK_CASES, mock_llm_perfect, exact_match)
    assert report.pass_rate == 1.0


def test_run_eval_one_wrong_has_correct_pass_rate():
    report = run_eval(MOCK_CASES, mock_llm_one_wrong, exact_match)
    assert report.pass_rate == pytest.approx(2 / 3)


def test_run_eval_returns_correct_number_of_results():
    report = run_eval(MOCK_CASES, mock_llm_perfect, exact_match)
    assert len(report.results) == 3


def test_vibe_check_hides_failures():
    """
    The key insight of Issue #1: vibe_check gives 100% pass rate
    even when the LLM is giving wrong answers.
    """
    report_vibe = run_eval(MOCK_CASES, mock_llm_vague, vibe_check)
    report_exact = run_eval(MOCK_CASES, mock_llm_vague, exact_match)

    assert report_vibe.pass_rate == 1.0   # vibe check: "looks fine!"
    assert report_exact.pass_rate == 0.0  # exact match: "completely wrong"


def test_run_eval_result_has_metric_name():
    report = run_eval(MOCK_CASES, mock_llm_perfect, exact_match)
    assert all(r.metric == "exact_match" for r in report.results)
