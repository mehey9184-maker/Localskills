#!/usr/bin/env python3
"""Validate the structure and key safety contracts of the LocalEats skill."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "SKILL.md"
EVALS = ROOT / "evals" / "evals.json"


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def main() -> None:
    if not SKILL.is_file():
        fail("SKILL.md is missing")
    content = SKILL.read_text(encoding="utf-8")
    if not content.startswith("---\n"):
        fail("YAML frontmatter must start the file")
    match = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
    if not match:
        fail("YAML frontmatter closing delimiter not found")
    front = match.group(1)
    name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
    if not name or name.group(1) != ROOT.name.replace("_", "-"):
        fail("skill name must match the directory name")
    desc = re.search(r"^description:\s*>-\n((?:^  .*\n?)+)", front, re.M)
    if not desc:
        fail("description must be a folded YAML block")
    description = " ".join(line.strip() for line in desc.group(1).splitlines())
    if len(description) > 1024:
        fail(f"description is too long ({len(description)} chars)")
    if len(content.splitlines()) >= 500:
        fail("SKILL.md must remain below 500 lines")

    # Check required policy concepts rather than brittle exact sentences.
    low = content.lower()
    concept_checks = {
        "production authority boundary": ("does not authorise production deployments" in low or "does not authorise production deployment" in low),
        "truthful claims": "do not fabricate" in low,
        "completion verification": any(term in low for term in ("prove completion", "verify completion", "never claim a task is complete")),
        "customer pickup routing": "localeats-pickup-launch" in low,
        "merchant pickup routing": "localeats-merchant-pickup" in low,
        "cross-repository boundaries": "cross-repository" in low,
        "bounded investigation": "five relevant implementation/test files" in low and "stop investigation" in low,
        "repository-local pickup authority": "repository-local skill is authoritative" in low,
        "cash-aware commercial reasoning": all(term in low for term in ("gmv", "cash collected", "contribution")),
    }
    for concept, ok in concept_checks.items():
        if not ok:
            fail(f"required operating concept missing: {concept}")

    # Ensure every Markdown reference link in the router resolves locally.
    for target in re.findall(r"\]\((references/[^)]+)\)", content):
        if not (ROOT / target).is_file():
            fail(f"missing reference file: {target}")
    for rel in ["references/product-context.md", "references/decision-framework.md",
                "references/ux-review.md", "references/growth-marketing.md",
                "references/engineering-delivery.md"]:
        if not (ROOT / rel).is_file():
            fail(f"required reference is missing: {rel}")

    if not EVALS.is_file():
        fail("evals/evals.json is missing")
    try:
        data = json.loads(EVALS.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"eval JSON is invalid: {exc}")
    cases = data.get("evals")
    if data.get("skill_name") != "localeats-intelligence" or not isinstance(cases, list) or len(cases) < 20:
        fail("evaluation file must identify this skill and contain at least 10 cases")
    ids = set()
    for case in cases:
        if not all(k in case for k in ("id", "name", "prompt", "expected_output", "assertions")):
            fail(f"evaluation case is incomplete: {case.get('id', '<unknown>')}")
        if case["id"] in ids:
            fail(f"duplicate evaluation case id: {case['id']}")
        ids.add(case["id"])
        if not isinstance(case["assertions"], list) or len(case["assertions"]) < 3:
            fail(f"evaluation case needs at least three assertions: {case['id']}")
        if case.get("test_layer") not in {"activation", "behaviour"}:
            fail(f"evaluation case must declare test_layer activation or behaviour: {case['id']}")

    print("PASS: frontmatter, description, size, references, safety contracts and evaluation cases are valid")
    print(f"Skill: {name.group(1)} | SKILL.md lines: {len(content.splitlines())} | Evals: {len(cases)}")
    print("Note: this is structural validation, not an agent-performance benchmark.")
    print("Note: activation tests require a skill-trigger/routing harness; they are not in-skill behaviour runs.")


if __name__ == "__main__":
    main()
