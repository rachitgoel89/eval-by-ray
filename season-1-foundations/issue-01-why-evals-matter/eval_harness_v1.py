"""
eval_harness_v1.py — Issue #1: Why "it looks good" is not an eval.

The simplest possible eval harness. Demonstrates the gap between
vibe-checking (non-empty = pass) and structured evaluation metrics.

Part of eval() · by Ray — evalbyray.substack.com
"""

from dataclasses import dataclass
from typing import Callable


@dataclass
class EvalCase:
    """A single input/expected pair to evaluate an LLM against."""
    input: str
    expected: str


@dataclass
class EvalResult:
    """The result of running one EvalCase through one metric."""
    input: str
    expected: str
    response: str
    passed: bool
    metric: str


@dataclass
class EvalReport:
    """Aggregated results from running all cases."""
    results: list[EvalResult]
    pass_rate: float

    def summary(self) -> str:
        passed = sum(1 for r in self.results if r.passed)
        total = len(self.results)
        return (
            f"Metric: {self.results[0].metric if self.results else 'none'}\n"
            f"Passed: {passed}/{total} ({self.pass_rate:.0%})\n"
        )


# ---------------------------------------------------------------------------
# Metrics
# ---------------------------------------------------------------------------

def vibe_check(response: str, expected: str = "") -> bool:
    """
    The wrong way to eval. Passes if the response is non-empty.
    Misses wrong answers, hallucinations, and confidently incorrect output.

    Note: accepts `expected` for interface compatibility but ignores it.
    """
    return len(response.strip()) > 0


def exact_match(response: str, expected: str) -> bool:
    """
    Strict equality after normalising case and whitespace.
    Useful for factual Q&A, classification, and structured output.
    """
    return response.strip().lower() == expected.strip().lower()


def contains_keywords(response: str, keywords: list[str]) -> bool:
    """
    Passes if all keywords appear in the response (case-insensitive).
    Useful when exact phrasing varies but key concepts must be present.
    """
    response_lower = response.lower()
    return all(kw.lower() in response_lower for kw in keywords)


# ---------------------------------------------------------------------------
# Eval runner
# ---------------------------------------------------------------------------

MetricFn = Callable[[str, str], bool]


def run_eval(
    cases: list[EvalCase],
    llm_fn: Callable[[str], str],
    metric_fn: MetricFn,
) -> EvalReport:
    """
    Run all cases through the LLM and score each with the given metric.

    Args:
        cases:     The eval dataset — input/expected pairs.
        llm_fn:    A callable that takes a prompt string and returns a response string.
        metric_fn: A scoring function (response, expected) -> bool.

    Returns:
        EvalReport with per-case results and aggregate pass_rate.
    """
    results = []
    for case in cases:
        response = llm_fn(case.input)
        passed = metric_fn(response, case.expected)
        results.append(
            EvalResult(
                input=case.input,
                expected=case.expected,
                response=response,
                passed=passed,
                metric=metric_fn.__name__,
            )
        )

    pass_rate = sum(r.passed for r in results) / len(results) if results else 0.0
    return EvalReport(results=results, pass_rate=pass_rate)


# ---------------------------------------------------------------------------
# Demo (run directly to see the failure mode)
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # A mock LLM that sounds confident but is often wrong
    def unreliable_llm(prompt: str) -> str:
        responses = {
            "capital of France?": "I believe it's Lyon, a beautiful city.",
            "capital of Germany?": "Berlin, definitely Berlin.",
            "capital of Japan?": "The capital is most likely Osaka.",
        }
        return responses.get(prompt, "I'm not sure but probably something important.")

    cases = [
        EvalCase("capital of France?", "Paris"),
        EvalCase("capital of Germany?", "Berlin"),
        EvalCase("capital of Japan?", "Tokyo"),
    ]

    print("=== Vibe Check (the wrong way) ===")
    report = run_eval(cases, unreliable_llm, vibe_check)
    print(report.summary())
    for r in report.results:
        print(f"  [{'+' if r.passed else '-'}] {r.input!r} → {r.response!r}")

    print("\n=== Exact Match (the right way) ===")
    report = run_eval(cases, unreliable_llm, exact_match)
    print(report.summary())
    for r in report.results:
        print(f"  [{'+' if r.passed else '-'}] {r.input!r} → {r.response!r}")
