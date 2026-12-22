# localeats-ux-review

Version 0.2.0 — rebuilt replacement specification.

- `SKILL.md`: skill instructions and LocalEats-specific boundaries.
- `evals/evals.json`: 22 human-graded scenario specifications.
- `QUALITY_REVIEW.md`: critical review, scoring rationale and validation limits.
- `SOURCES.md`: LocalEats primary references and external methodology sources.

Run the structural validator:

```bash
python scripts/validate_skill.py
```

The scenarios are specifications, not observed AI results. Run them in clean sessions against no-skill and revised-skill baselines before claiming performance.

## Founder design preference
For visual polish of actionable cards, see [DESIGN.md](DESIGN.md). The design system preserves LocalEats branding and prioritizes smooth, accessible task completion over decorative animation.
