#!/usr/bin/env python3
"""Structural validation for the LocalEats UX Review skill package."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
EVALS = ROOT / "evals" / "evals.json"
README = ROOT / "README.md"
QUALITY = ROOT / "QUALITY_REVIEW.md"
DESIGN = ROOT / "DESIGN.md"
STUDIO = ROOT / "DESIGN-STUDIO.md"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> None:
    for path in (SKILL, EVALS, README, QUALITY, DESIGN, STUDIO):
        if not path.is_file():
            fail(f"missing required file: {path.relative_to(ROOT)}")

    text = SKILL.read_text(encoding="utf-8")
    lines = text.splitlines()
    if len(lines) > 500:
        fail(f"SKILL.md has {len(lines)} lines; maximum is 500")
    if not text.startswith("---\n"):
        fail("SKILL.md must start with YAML frontmatter")
    closing = text.find("\n---\n", 4)
    if closing < 0:
        fail("could not locate closing YAML frontmatter")
    frontmatter = text[4:closing]
    if not re.search(r"(?m)^name:\s*localeats-ux-review\s*$", frontmatter):
        fail("frontmatter name does not match directory/skill name")
    if not re.search(r"(?m)^description:\s*>-?\s*$", frontmatter):
        fail("frontmatter description is missing or not a folded scalar")

    try:
        data = json.loads(EVALS.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid evals JSON: {exc}")

    if data.get("skill_name") != "localeats-ux-review":
        fail("evals skill_name does not match")
    if data.get("version") != "0.3.0":
        fail("evals version must be 0.3.0")
    cases = data.get("evals")
    if not isinstance(cases, list) or not cases:
        fail("evals must be a non-empty list")

    ids: set[str] = set()
    for i, case in enumerate(cases, start=1):
        for field in ("id", "name", "prompt", "expected_output", "assertions", "risk"):
            if field not in case:
                fail(f"case {i} missing {field}")
        if case["id"] in ids:
            fail(f"duplicate evaluation id: {case['id']}")
        ids.add(case["id"])
        if not isinstance(case["assertions"], list) or not case["assertions"]:
            fail(f"case {case['id']} has no assertions")

    if len(cases) != 28:
        fail(f"expected 28 cases, found {len(cases)}")

    # Check links that are explicitly local relative paths in Markdown.
    for md in (README, QUALITY, DESIGN, STUDIO):
        body = md.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", body):
            if "://" in target or target.startswith("#"):
                continue
            if not (md.parent / target).resolve().exists():
                fail(f"broken relative link in {md.name}: {target}")

    if "(DESIGN.md)" not in text or "(DESIGN-STUDIO.md)" not in text:
        fail("skill must link the action-card design system")

    print("PASS: skill metadata and line limit")
    print("PASS: required package files")
    print(f"PASS: {len(cases)} evaluation cases; {len(ids)} unique IDs")
    print("PASS: evaluation assertions and local links")
    print("NOTE: structural validation is not an agent performance test")


if __name__ == "__main__":
    main()
