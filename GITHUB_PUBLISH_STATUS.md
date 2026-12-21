# GitHub publication status

**Status: published and structurally audited.**

- Repository: https://github.com/mehey9184-maker/Localskills
- Owner: `mehey9184-maker`
- Default branch: `main`
- Visibility observed during audit: **Public**
- Collection revision: **v0.8.0**
- Canonical-structure commit: `938d981b757628bd334ca66f70661efc26bac3e4`
- Audit date: 22 December 2026

## Repository audit

The initial upload contained the full collection, but all 52 files had been placed in the repository root. Duplicate-safe filenames such as `SKILL (15).md`, `evals (21).json` and `QUALITY_REVIEW (28).md` were produced because files from different skill folders shared names.

The files were reorganised in the canonical-structure commit, reusing the existing Git blobs rather than rewriting the content.

Verified after the reorganisation:

- 52 files in the repository tree; no tree truncation.
- Eight individual `SKILL.md` files, each in its own correctly named skill folder.
- Eight per-skill evaluation JSON files. Each parses and declares the matching skill name and version `0.2.0`.
- Aggregate evaluation catalogue `LocalEats/evals/evals.json`: version `0.8.0`, 171 cases, 171 unique IDs, no duplicate IDs.
- Collection README, LocalEats README, quality reviews, source notes, coordinator references and validation scripts are present.
- No leftover duplicate-suffixed flattened files remain at the repository root.
- The root README remains at the repository root, and the four collection-level administration files are kept there.

## Intended layout

```text
LocalSkills/
├── README.md
├── GITHUB_PUBLISH_STATUS.md
├── GITHUB_SETUP.md
├── REVIEW_TRACKER.md
└── LocalEats/
    ├── localeats-intelligence/
    ├── localeats-product-strategy/
    ├── localeats-customer-research/
    ├── localeats-growth-marketing/
    ├── localeats-ux-review/
    ├── localeats-engineering-delivery/
    ├── localeats-pickup-launch/
    ├── localeats-merchant-pickup/
    ├── evals/
    ├── references/   # coordinator references are under localeats-intelligence
    └── scripts/
```

## Important testing limitation

The 171 evaluation cases are **test specifications, not test results**. No isolated agent-session execution, with-skill versus no-skill comparison, or measured performance benchmark is certified by this repository-structure audit. The individual written-specification scores in `REVIEW_TRACKER.md` must not be described as model reliability or task-success percentages.

The collection is separate from `LocalEats-app` and `LocalEats-Dashboard.2`. No application repository was modified as part of this audit.
