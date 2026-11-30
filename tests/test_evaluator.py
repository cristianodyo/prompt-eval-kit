
import unittest

from prompt_eval.evaluator import evaluate_response


class TestEvaluateResponse(unittest.TestCase):

    def test_expected_content(self):
        result = evaluate_response(
            response="Artificial intelligence improves productivity.",
            expected_contains=["artificial intelligence"],
        )

        self.assertTrue(result["passed"])
        self.assertEqual(result["score"], 100.0)

    def test_missing_expected_content(self):
        result = evaluate_response(
            response="Technology improves productivity.",
            expected_contains=["artificial intelligence"],
        )

        self.assertFalse(result["passed"])
        self.assertEqual(result["score"], 0.0)

    def test_forbidden_content(self):
        result = evaluate_response(
            response="This is a safe response.",
            forbidden_contains=["dangerous"],
        )

        self.assertTrue(result["passed"])

    def test_minimum_length(self):
        result = evaluate_response(
            response="Short answer",
            min_length=50,
        )

        self.assertFalse(result["passed"])

    def test_empty_response(self):
        result = evaluate_response(
            response="",
            expected_contains=["hello"],
        )

        self.assertFalse(result["passed"])


if __name__ == "__main__":
    unittest.main()
