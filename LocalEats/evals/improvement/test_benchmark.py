import unittest
from benchmark import manifest, assess, SAMPLE


def synthetic_records():
    result = []
    for case in manifest():
        arms = ("baseline", "with_skill") if case["layer"] == "behaviour" else ("automatic_routing",)
        for arm in arms:
            result.append({"id": case["id"], "arm": arm, "model": "fixture", "client": "fixture",
                           "commit": "fixture", "fixture_revision": "fixture", "output_ref": "synthetic",
                           "trace_ref": "synthetic", "grader": "fixture", "session_id": str(len(result)),
                           "input_tokens": 1, "output_tokens": 1, "tool_calls": 0,
                           "grades": [{"assertion": a, "result": "PASS", "evidence": "synthetic"}
                                      for a in case["assertions"]]})
    return result


class BenchmarkContract(unittest.TestCase):
    def test_sample(self):
        self.assertEqual(len(SAMPLE), 11)
        self.assertEqual(len(manifest()), 26)
        self.assertEqual(len({c["id"] for c in manifest()}), 26)

    def test_complete_synthetic(self):
        result = assess(synthetic_records())
        self.assertEqual(result["baseline"]["runs"], 22)
        self.assertEqual(result["with_skill"]["runs"], 22)
        self.assertEqual(result["automatic_routing"]["runs"], 4)

    def test_incomplete(self):
        with self.assertRaisesRegex(ValueError, "Incomplete"):
            assess(synthetic_records()[:-1])

    def test_missing_evidence(self):
        records = synthetic_records()
        records[0]["grades"][0]["evidence"] = ""
        with self.assertRaisesRegex(ValueError, "invalid assertion grade"):
            assess(records)

    def test_mismatched_pair(self):
        records = synthetic_records()
        records[0]["model"] = "other"
        with self.assertRaisesRegex(ValueError, "paired sessions differ"):
            assess(records)

    def test_duplicate_session(self):
        records = synthetic_records()
        records[1]["session_id"] = records[0]["session_id"]
        with self.assertRaisesRegex(ValueError, "distinct fresh session"):
            assess(records)


if __name__ == "__main__":
    unittest.main()
