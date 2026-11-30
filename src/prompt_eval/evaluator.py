
from typing import Any


def evaluate_response(
    response: str,
    expected_contains: list[str] | None = None,
    forbidden_contains: list[str] | None = None,
    min_length: int | None = None,
) -> dict[str, Any]:
    """
    Evaluate an AI response against a set of basic criteria.
    """

    checks = {}

    if expected_contains:
        checks["expected_contains"] = all(
            term.lower() in response.lower()
            for term in expected_contains
        )

    if forbidden_contains:
        checks["forbidden_contains"] = not any(
            term.lower() in response.lower()
            for term in forbidden_contains
        )

    if min_length is not None:
        checks["min_length"] = len(response) >= min_length

    total = len(checks)
    passed = sum(checks.values())

    score = (passed / total * 100) if total else 100.0

    return {
        "score": round(score, 2),
        "passed": passed == total,
        "checks": checks,
        "total_checks": total,
    }
