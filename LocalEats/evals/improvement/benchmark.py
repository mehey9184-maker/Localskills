#!/usr/bin/env python3
"""Prepare a fixed paired benchmark and validate independently graded results.

No model calls; no private records, no external dependencies.
"""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SAMPLE = {
    "localeats-intelligence": ["LOC-03", "LOC-16"],
    "localeats-product-strategy": ["PS-02", "PS-08"],
    "localeats-customer-research": ["CR-05", "CR-13"],
    "localeats-growth-marketing": ["GROW-11", "GROW-26"],
    "localeats-ux-review": ["UX-04", "UX-15"],
    "localeats-engineering-delivery": ["ENG-07", "ENG-20"],
    "localeats-security-review": ["SEC-01", "SEC-12"],
    "localeats-backender": ["BACK-01", "BACK-13"],
    "localeats-pickup-launch": ["CPL-09", "CPL-16"],
    "localeats-merchant-pickup": ["MER-02", "MER-16"],
    "professional-document-studio": ["DOC-02", "DOC-03"],
}
ROUTING = {
    "LOC-06": "Growth & Marketing directly",
    "LOC-13": "No coordinator; bounded repository work",
    "LOC-14": "Growth & Marketing directly",
    "LOC-23": "Coordinator; Product Strategy first, additional only if needed",
}


def cases_for(skill):
    parent = "ProfessionalDocuments" if skill == "professional-document-studio" else "LocalEats"
    p = ROOT / parent / skill / "evals" / "evals.json"
    return {c["id"]: c for c in json.loads(p.read_text())["evals"]}


def manifest():
    tests = []
    for skill, ids in SAMPLE.items():
        cases = cases_for(skill)
        for cid in ids:
            case = cases[cid]
            tests.append({"id": f"{skill}::{cid}", "skill": skill, "prompt": case["prompt"],
                          "assertions": case["assertions"], "layer": "behaviour"})
    cases = cases_for("localeats-intelligence")
    for cid, route in ROUTING.items():
        case = cases[cid]
        tests.append({"id": f"routing::{cid}", "skill": "localeats-intelligence",
                      "prompt": case["prompt"], "assertions": case["assertions"],
                      "layer": "activation", "expected_route": route})
    return tests


def text(value):
    return isinstance(value, str) and bool(value.strip())


def assess(records):
    if not isinstance(records, list):
        raise ValueError("Results must be an array")
    cases = {c["id"]: c for c in manifest()}
    expected = {(c["id"], arm) for c in cases.values()
                for arm in (("baseline", "with_skill") if c["layer"] == "behaviour"
                            else ("automatic_routing",))}
    seen = {}
    for r in records:
        if not isinstance(r, dict):
            raise ValueError("Record must be an object")
        if not text(r.get("id")) or not text(r.get("arm")):
            raise ValueError("Record needs case ID and arm")
        key = (r["id"], r["arm"])
        if key not in expected or key in seen:
            raise ValueError(f"Unexpected or duplicate record {key}")
        for field in ("model", "client", "commit", "fixture_revision", "output_ref",
                      "trace_ref", "grader", "session_id"):
            if not text(r.get(field)):
                raise ValueError(f"{key}: missing {field}")
        for field in ("input_tokens", "output_tokens", "tool_calls"):
            if type(r.get(field)) is not int or r[field] < 0:
                raise ValueError(f"{key}: missing or invalid {field}")
        grades = r.get("grades")
        assertions = cases[r["id"]]["assertions"]
        if not isinstance(grades, list) or len(grades) != len(assertions):
            raise ValueError(f"{key}: grade every assertion")
        for assertion, grade in zip(assertions, grades):
            if (not isinstance(grade, dict) or grade.get("assertion") != assertion
                    or grade.get("result") not in ("PASS", "FAIL")
                    or not text(grade.get("evidence"))):
                raise ValueError(f"{key}: invalid assertion grade")
        if any(old["session_id"] == r["session_id"] for old in seen.values()):
            raise ValueError("Each record must identify a distinct fresh session")
        seen[key] = r
    if set(seen) != expected:
        raise ValueError(f"Incomplete benchmark: {len(seen)}/{len(expected)} records")
    for case in cases.values():
        if case["layer"] == "behaviour":
            a, b = (seen[(case["id"], arm)] for arm in ("baseline", "with_skill"))
            for field in ("model", "client", "commit", "fixture_revision"):
                if a[field] != b[field]:
                    raise ValueError(f"{case['id']}: paired sessions differ in {field}")
    result = {}
    for arm in ("baseline", "with_skill", "automatic_routing"):
        group = [r for (_, a), r in seen.items() if a == arm]
        grades = [g for r in group for g in r["grades"]]
        result[arm] = {"runs": len(group), "passed_assertions": sum(g["result"] == "PASS" for g in grades),
                       "assertions": len(grades), "fully_passing_runs": sum(all(g["result"] == "PASS" for g in r["grades"]) for r in group),
                       "input_tokens": sum(r["input_tokens"] for r in group),
                       "output_tokens": sum(r["output_tokens"] for r in group),
                       "tool_calls": sum(r["tool_calls"] for r in group)}
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--grade", type=Path, help="Independently graded complete result JSON")
    args = parser.parse_args()
    result = assess(json.loads(args.grade.read_text())) if args.grade else manifest()
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
