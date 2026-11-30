
from typing import Any


def calculate_metrics(
    evaluation_results: dict[str, Any],
) -> dict[str, Any]:
    """
    Calculate performance metrics from prompt evaluation results.
    """

    results = evaluation_results.get("results", [])

    if not results:
        return {
            "average_score": 0.0,
            "pass_rate": 0.0,
            "total_tests": 0,
            "passed": 0,
            "failed": 0,
        }

    scores = [
        result.get("score", 0.0)
        for result in results
    ]

    total = len(results)
    passed = sum(
        1 for result in results
        if result.get("passed", False)
    )

    return {
        "average_score": round(sum(scores) / total, 2),
        "pass_rate": round(passed / total * 100, 2),
        "total_tests": total,
        "passed": passed,
        "failed": total - passed,
    }
