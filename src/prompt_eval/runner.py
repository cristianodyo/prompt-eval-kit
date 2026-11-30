
from typing import Any

from prompt_eval.evaluator import evaluate_response


def run_tests(test_cases: list[dict[str, Any]]) -> dict[str, Any]:
    """
    Run a collection of AI response evaluation tests.
    """

    results = []

    for case in test_cases:
        evaluation = evaluate_response(
            response=case.get("response", ""),
            expected_contains=case.get("expected_contains"),
            forbidden_contains=case.get("forbidden_contains"),
            min_length=case.get("min_length"),
        )

        results.append({
            "name": case.get("name", "Unnamed test"),
            **evaluation,
        })

    total = len(results)
    passed = sum(1 for result in results if result["passed"])

    return {
        "total_tests": total,
        "passed": passed,
        "failed": total - passed,
        "success_rate": round(
            passed / total * 100, 2
        ) if total else 0.0,
        "results": results,
    }
