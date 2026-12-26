"""Regression tests for catalogue schema and exact source parity (synthetic)."""
import json
import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import validate_collection as validator

CASE = {"id": "X-01", "name": "A case", "prompt": "Test prompt",
        "expected_output": "Observable output", "assertions": ["First", "Second"]}
AGG = {**CASE, "id": "demo::X-01", "target_skill": "demo",
       "source_case_id": "X-01", "test_layer": "behaviour"}


class CollectionValidation(unittest.TestCase):
    def setUp(self):
        self.enterContext(contextlib.redirect_stdout(io.StringIO()))

    def check_file(self, data):
        with tempfile.TemporaryDirectory() as root:
            path = Path(root) / "evals.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            return validator.validate_eval(path, "demo", minimum=1)

    def test_valid(self):
        self.assertEqual(self.check_file({"skill_name": "demo", "evals": [CASE]}), 1)

    def test_invalid_cases(self):
        for key, value in [("id", []), ("name", " "), ("prompt", True),
                           ("expected_output", {}), ("assertions", [1, "Second"]),
                           ("assertions", ["Repeat", "Repeat"])]:
            with self.subTest(key=key, value=value), self.assertRaises(SystemExit):
                self.check_file({"skill_name": "demo", "evals": [{**CASE, key: value}]})

    def test_exact_aggregate(self):
        validator.validate_aggregate({"total_cases": 1, "evals": [AGG]},
                                     {"demo": [CASE]})

    def test_same_count_but_wrong_content(self):
        for key, value in [("prompt", "Different"), ("id", "demo::X-02"),
                           ("target_skill", "other"), ("source_case_id", "X-02"),
                           ("assertions", ["Other", "Second"])]:
            with self.subTest(key=key), self.assertRaises(SystemExit):
                validator.validate_aggregate({"total_cases": 1, "evals": [{**AGG, key: value}]},
                                             {"demo": [CASE]})

    def test_malformed_root_and_case(self):
        for data in [[], {"skill_name": "demo", "evals": [1]}]:
            with self.subTest(data=data), self.assertRaises(SystemExit):
                self.check_file(data)


if __name__ == "__main__":
    unittest.main()
