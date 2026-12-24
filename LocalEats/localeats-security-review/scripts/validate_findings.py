#!/usr/bin/env python3
"""Validate evidence fields in a security report; not a vulnerability scanner."""
import json
import sys
from pathlib import Path

SEVERITIES = {"critical", "high", "medium", "low"}
STATUSES = {"observed-source", "reproduced-isolated", "possible", "dismissed", "repair-verified"}
REQUIRED = ("id", "title", "repository", "commit", "location", "severity", "status",
            "source", "trace", "sink_or_decision", "missing_defense", "reachability",
            "assumptions", "impact", "recommendation", "evidence", "positive_control")

def validate(report):
    if not isinstance(report, dict) or not isinstance(report.get("findings"), list):
        raise ValueError("Report must contain a findings array")
    ids = set()
    for n, item in enumerate(report["findings"], 1):
        if not isinstance(item, dict):
            raise ValueError(f"Finding {n} is not an object")
        absent = [key for key in REQUIRED if key not in item or item[key] in ("", None, [], {})]
        if absent:
            raise ValueError(f"Finding {n} lacks: {', '.join(absent)}")
        if item["id"] in ids:
            raise ValueError(f"Duplicate finding ID: {item['id']}")
        ids.add(item["id"])
        if item["severity"] not in SEVERITIES or item["status"] not in STATUSES:
            raise ValueError(f"Finding {item['id']}: invalid severity/status")
        if not isinstance(item["trace"], list) or len(item["trace"]) < 2:
            raise ValueError(f"Finding {item['id']}: trace needs at least two ordered steps")
        if not isinstance(item["evidence"], list) or not item["evidence"]:
            raise ValueError(f"Finding {item['id']}: evidence must be a nonempty list")
        if item["status"] == "repair-verified":
            for field in ("before_result", "after_result", "regression_result"):
                if not item.get(field):
                    raise ValueError(f"Finding {item['id']}: repair verification lacks {field}")
        if item["status"] == "dismissed" and not item.get("dismissal_reason"):
            raise ValueError(f"Finding {item['id']}: dismissal lacks dismissal_reason")
    return len(ids)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python validate_findings.py report.json")
    try:
        count = validate(json.loads(Path(sys.argv[1]).read_text()))
        print(f"PASS: {count} unique findings have required evidence fields (not proof of security)")
    except (OSError, ValueError, TypeError) as exc:
        raise SystemExit(f"FAIL: {exc}")
