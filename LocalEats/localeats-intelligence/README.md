# LocalEats Intelligence skill

A standalone, project-aware Agent Skill for LocalEats strategy, cross-domain LocalEats decisions and coordination. It routes narrow work to focused skills.

## Contents

- `SKILL.md` — activation, operating contract and task router.
- `references/` — project context, prioritisation, UX, growth/marketing and engineering procedures.
- `evals/evals.json` — 23 LocalEats scenarios (including activation/routing cases) with expected outcomes and assertions.
- `QUALITY_REVIEW.md` — self-scoring rubric, iteration notes and limitations.
- `SOURCES.md` — research provenance.
- `scripts/validate_skill.py` — local structural validator.

## Install/use

Place this whole `localeats-intelligence/` folder in the skills directory of the umbrella skills repository. Keep it independent from the other skills. The main skill's `name` is `localeats-intelligence`.

At runtime, the current Customer and Merchant pickup skills in their respective application repositories are authoritative. The umbrella collection also contains dated fallback snapshots; do not read both copies by default.

## Validation

Run:

```bash
python scripts/validate_skill.py
```

Validation checks metadata, required routing/efficiency/safety concepts, evaluation JSON and local references. It does not execute an AI agent or prove runtime task performance. Activation scenarios also require a client trigger/routing harness.
