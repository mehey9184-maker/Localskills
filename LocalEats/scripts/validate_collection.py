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


def nonblank_text(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def read_eval_cases(path: Path, expected_name: str, minimum: int = 3,
                    name_key: str = "skill_name") -> list[dict]:
    if not path.is_file():
        fail(f"missing eval file: {path}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        fail(f"{path}: invalid JSON: {exc}")
    if not isinstance(data, dict) or data.get(name_key) != expected_name:
        fail(f"{path}: {name_key} must be {expected_name}")
    cases = data.get("evals")
    if not isinstance(cases, list) or len(cases) < minimum:
        fail(f"{path}: expected at least {minimum} evaluation cases")
    ids: set[str] = set()
    for case in cases:
        if not isinstance(case, dict):
            fail(f"{path}: case must be an object")
        for key in ("id", "name", "prompt", "expected_output"):
            if not nonblank_text(case.get(key)):
                fail(f"{path}: case needs nonblank text {key}")
        cid = case["id"]
        if cid in ids:
            fail(f"{path}: duplicate case id {cid}")
        ids.add(cid)
        assertions = case.get("assertions")
        if (not isinstance(assertions, list) or len(assertions) < 2
                or not all(nonblank_text(a) for a in assertions)
                or len({a.strip() for a in assertions}) != len(assertions)):
            fail(f"{path}: case {cid} needs at least two distinct nonblank text assertions")
    return cases


def validate_eval(path: Path, expected_name: str, minimum: int = 3) -> int:
    return len(read_eval_cases(path, expected_name, minimum))


def validate_aggregate(aggregate: object, source_cases: dict[str, list[dict]]) -> None:
    expected = {f"{skill}::{case['id']}": (skill, case)
                for skill, cases in source_cases.items() for case in cases}
    if not isinstance(aggregate, dict) or not isinstance(aggregate.get("evals"), list):
        fail("aggregate eval catalogue must contain an evals array")
    entries = aggregate["evals"]
    if type(aggregate.get("total_cases")) is not int or aggregate["total_cases"] != len(entries):
        fail("aggregate eval total_cases does not match the case count")
    seen = set()
    for case in entries:
        if not isinstance(case, dict) or not nonblank_text(case.get("id")):
            fail("aggregate case needs a text ID")
        cid = case["id"]
        if cid in seen or cid not in expected:
            fail(f"aggregate duplicate or unknown case {cid}")
        seen.add(cid)
        skill, source = expected[cid]
        if case.get("target_skill") != skill or case.get("source_case_id") != source["id"]:
            fail(f"aggregate {cid}: incorrect source identity")
        for field in ("name", "prompt", "expected_output", "assertions"):
            if case.get(field) != source[field]:
                fail(f"aggregate {cid}: differs from source {field}")
    if seen != set(expected):
        fail(f"aggregate missing cases: {sorted(set(expected) - seen)}")


def main() -> None:
    total_cases = 0
    source_cases = {}
    print("LocalEats skills collection validation")
    for dirname in SKILL_DIRS:
        folder = ROOT / dirname
        skill_path = folder / "SKILL.md"
        if not folder.is_dir() or not skill_path.is_file():
            fail(f"missing skill folder or SKILL.md: {dirname}")
        name, description, content = parse_frontmatter(skill_path)
        if name != dirname:
            fail(f"{skill_path}: frontmatter name {name!r} does not match directory {dirname!r}")
        source_cases[name] = read_eval_cases(folder / "evals" / "evals.json", name)
        eval_count = len(source_cases[name])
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
    validate_aggregate(aggregate, source_cases)
    print(f"PASS aggregate evaluation catalogue: {total_cases} uniquely identified cases")
    document_folder = ROOT.parent / "ProfessionalDocuments" / "professional-document-studio"
    doc_name, _, doc_content = parse_frontmatter(document_folder / "SKILL.md")
    if doc_name != document_folder.name:
        fail("Professional Document Studio skill name does not match directory")
    doc_cases = read_eval_cases(document_folder / "evals" / "evals.json", doc_name, name_key="skill")
    print(f"PASS {doc_name:34} lines={len(doc_content.splitlines()):3} evals={len(doc_cases)}")
    print(f"PASS: 11 skills, {total_cases + len(doc_cases)} case specifications")
    print("PASS: all skill metadata, size limits, references and evaluation assets are structurally valid")
    print("LIMITATION: structural validation does not execute an agent or measure task success")


if __name__ == "__main__":
    main()
