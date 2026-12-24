# LocalSkills

**Collection revision: 1.0.0.** Ten LocalEats skills. Security Review and Backender have independent source-only fixture exercises; Backender includes an executable synthetic failure lab. Full scenario and production validation remain outstanding.

A home for independent, reusable skills supporting the LocalEats ecosystem and future local ventures.

## Current organisation

```text
LocalSkills/
└── LocalEats/
    ├── localeats-intelligence/
    ├── localeats-product-strategy/
    ├── localeats-customer-research/
    ├── localeats-growth-marketing/
    ├── localeats-ux-review/
    ├── localeats-engineering-delivery/
    ├── localeats-security-review/
    ├── localeats-backender/
    ├── localeats-pickup-launch/       # snapshot from LocalEats-app
    ├── localeats-merchant-pickup/     # snapshot from LocalEats-Dashboard.2
    ├── evals/
    └── scripts/
```

Each directory with `SKILL.md` is an independently invocable skill. Skills remain separate; the LocalEats Intelligence skill is the coordinator and routes to focused specialists only when needed. The Customer and Merchant pickup skills are preserved as focused source snapshots, not merged into the new skills.

## Working rules

- Keep venture-specific skills in separate top-level folders. Do not merge LocalEats with LocalMarket, LocalRide, LocalCover, LocalPay or unrelated concepts.
- Put new LocalEats skills under `LocalEats/` and give each its own `SKILL.md` and `evals/evals.json`.
- Keep shared product facts and the canonical idea register in their existing authoritative project documentation; do not create conflicting copies.
- Do not claim a skill works because it has a high self-score. Run its evaluation prompts in a clean agent session and capture observable evidence.
- Never weaken repository or owner safety requirements to improve evaluation scores.

## Validate

From the repository root, run:

```bash
python LocalEats/scripts/validate_collection.py
```

Then run individual skill evals in isolated sessions. See `LocalEats/QUALITY_REVIEW.md` for the scoring rubric and limitations.

## Add another venture later

Create a new sibling folder at the repository root, such as `LocalMarket/`, only when that venture's skills are ready. Keep cross-venture references explicit; do not assume all business rules are shared.
