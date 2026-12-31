import unittest
from validate_findings import validate

def case():
    return {"id":"F-001","title":"Fictional source-only issue","repository":"example","commit":"fixture",
      "location":"example.ts:1-2","severity":"medium","status":"observed-source","source":"request input",
      "trace":["entry","decision"],"sink_or_decision":"authorization decision","missing_defense":"ownership",
      "reachability":"source only","assumptions":"runtime unverified","impact":"potential exposure",
      "recommendation":"check trusted scope","evidence":["source review"],"positive_control":"own account permitted"}

class EvidenceValidation(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate({"findings":[case()]}),1)
    def test_missing(self):
        x=case(); del x["location"]
        with self.assertRaisesRegex(ValueError,"location"): validate({"findings":[x]})
    def test_duplicate(self):
        with self.assertRaisesRegex(ValueError,"Duplicate"): validate({"findings":[case(),case()]})
    def test_repair_needs_proof(self):
        x=case(); x["status"]="repair-verified"
        with self.assertRaisesRegex(ValueError,"before_result"): validate({"findings":[x]})
        x.update(before_result="old fails",after_result="new passes",regression_result="all targeted passed")
        self.assertEqual(validate({"findings":[x]}),1)
    def test_dismissal_needs_reason(self):
        x=case(); x["status"]="dismissed"
        with self.assertRaisesRegex(ValueError,"dismissal_reason"): validate({"findings":[x]})

    def test_invalid_evidence_types(self):
        for field, value in [
            ("id", []), ("id", 7), ("title", True), ("location", " "),
            ("severity", {}), ("status", []), ("trace", ["entry", None]),
            ("trace", ["entry", 1]), ("evidence", [False]),
            ("positive_control", {"unverified": "yes"}), ("assumptions", 1),
        ]:
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                validate({"findings": [{**case(), field: value}]})

    def test_status_proof_must_be_text(self):
        x = {**case(), "status": "repair-verified", "before_result": True,
             "after_result": "new passes", "regression_result": "passed"}
        with self.assertRaises(ValueError): validate({"findings": [x]})
        x = {**case(), "status": "dismissed", "dismissal_reason": " "}
        with self.assertRaises(ValueError): validate({"findings": [x]})

if __name__ == "__main__":
    unittest.main()
