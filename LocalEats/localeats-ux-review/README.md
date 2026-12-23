# localeats-ux-review

Version 0.3.0 — expanded design studio guidance, preserving the existing review method.

- `SKILL.md`: skill instructions and LocalEats-specific boundaries.
- `evals/evals.json`: 28 human-graded scenario specifications.
- `QUALITY_REVIEW.md`: critical review, scoring rationale and validation limits.
- `SOURCES.md`: LocalEats primary references and external methodology sources.

Run the structural validator:

```bash
python scripts/validate_skill.py
```

The scenarios are specifications, not observed AI results. Run them in clean sessions against no-skill and revised-skill baselines before claiming performance.

## Founder design preference
For visual polish of actionable cards, see [DESIGN.md](DESIGN.md). The design system preserves LocalEats branding and prioritizes smooth, accessible task completion over decorative animation.

For broader visual work, read [DESIGN-STUDIO.md](DESIGN-STUDIO.md): food-first advertising, print menus, QR signs, premium core UI, guided onboarding, motion, performance and validation.
