#!/usr/bin/env python3
"""Structural validator for the LocalEats skills collection.

This validates file structure, metadata, local references and evaluation assets.
It does not execute skills or benchmark an LLM.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL_DIRS = [
    "localeats-intelligence",
    "localeats-product-strategy",
    "localeats-customer-research",
    "localeats-growth-marketing",
    "localeats-ux-review",
    "localeats-engineering-delivery",
    "localeats-security-review",
    "localeats-backender",
    "localeats-pickup-launch",
    "localeats-merchant-pickup",
]


def fail(message: str) -> None:
    print(f"FAIL: {message}")
    raise SystemExit(1)


def parse_frontmatter(path: Path) -> tuple[str, str, str]:
    content = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", content, re.S)
    if not match:
        fail(f"{path}: missing valid frontmatter block")
    front = match.group(1)
    name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front, re.M)
    if not name_match:
        fail(f"{path}: missing valid skill name")
    desc_match = re.search(r"^description:\s*>-\n((?:^  .*\n?)+)", front, re.M)
    if desc_match:
        description = " ".join(line.strip() for line in desc_match.group(1).splitlines())
    else:
        scalar = re.search(r"^description:\s*(['\"])(.*?)\1\s*$", front, re.M)
        if not scalar:
            fail(f"{path}: description must be a valid YAML scalar or folded block")
        description = scalar.group(2)
    if not description.strip() or len(description) > 1024:
        fail(f"{path}: description missing or too long ({len(description)} chars)")
    lines = len(content.splitlines())
    if lines >= 500:
        fail(f"{path}: SKILL.md exceeds 499 lines ({lines})")
    return name_match.group(1), description, content


def validate_eval(path: Path, expected_name: str, minimum: int = 3) -> int:
    if not path.is_file():
        fail(f"missing eval file: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"{path}: invalid JSON: {exc}")
    if data.get("skill_name") != expected_name:
        fail(f"{path}: skill_name must be {expected_name}")
    cases = data.get("evals")
    if not isinstance(cases, list) or len(cases) < minimum:
        fail(f"{path}: expected at least {minimum} evaluation cases")
    ids: set[str] = set()
    for case in cases:
        for key in ("id", "name", "prompt", "expected_output", "assertions"):
            if key not in case:
                fail(f"{path}: case is missing {key}")
        cid = str(case["id"])
        if cid in ids:
            fail(f"{path}: duplicate case id {cid}")
        ids.add(cid)
        if not isinstance(case["assertions"], list) or len(case["assertions"]) < 2:
            fail(f"{path}: case {cid} needs at least two assertions")
    return len(cases)


def main() -> None:
    total_cases = 0
    print("LocalEats skills collection validation")
    for dirname in SKILL_DIRS:
        folder = ROOT / dirname
        skill_path = folder / "SKILL.md"
        if not folder.is_dir() or not skill_path.is_file():
            fail(f"missing skill folder or SKILL.md: {dirname}")
        name, description, content = parse_frontmatter(skill_path)
        if name != dirname:
            fail(f"{skill_path}: frontmatter name {name!r} does not match directory {dirname!r}")
        eval_count = validate_eval(folder / "evals" / "evals.json", name)
        total_cases += eval_count
        # Validate same-folder references for the master skill.
        if dirname == "localeats-intelligence":
            for target in re.findall(r"\]\((references/[^)]+)\)", content):
                if not (folder / target).is_file():
                    fail(f"{skill_path}: unresolved local reference {target}")
            for rel in (
                "references/product-context.md",
                "references/decision-framework.md",
                "references/ux-review.md",
                "references/growth-marketing.md",
                "references/engineering-delivery.md",
            ):
                if not (folder / rel).is_file():
                    fail(f"{skill_path}: missing master reference {rel}")
        print(f"PASS {name:34} lines={len(content.splitlines()):3} evals={eval_count}")

    # Validate aggregate suite and master legacy script assets.
    aggregate_path = ROOT / "evals" / "evals.json"
    try:
        aggregate = json.loads(aggregate_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"aggregate eval catalogue invalid: {exc}")
    if aggregate.get("total_cases") != len(aggregate.get("evals", [])):
        fail("aggregate eval total_cases does not match the case count")
    if len(aggregate.get("evals", [])) != total_cases:
        fail("aggregate eval catalogue does not include every per-skill case")
    aggregate_ids = [str(case.get("id", "")) for case in aggregate.get("evals", [])]
    if len(aggregate_ids) != len(set(aggregate_ids)):
        fail("aggregate eval catalogue has duplicate namespaced IDs")
    print(f"PASS aggregate evaluation catalogue: {total_cases} uniquely identified cases")
    print("PASS: all skill metadata, size limits, references and evaluation assets are structurally valid")
    print("LIMITATION: structural validation does not execute an agent or measure task success")


if __name__ == "__main__":
    main()
