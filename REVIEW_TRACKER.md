# LocalSkills review tracker

**Updated:** 22 December 2026  
**Collection:** v0.8.0

Scores below are critical assessments of written specifications. They are not model performance, reliability or task-success percentages.

| Sequence | Skill | Original critical assessment | Revised specification assessment | Status |
|---:|---|---:|---:|---|
| 1 | `localeats-intelligence` | 58/100 | 76/100 | v0.2.0; pending isolated agent tests |
| 2 | `localeats-product-strategy` | 64/100 | 81/100 | v0.2.0; pending isolated agent tests |
| 3 | `localeats-customer-research` | 58/100 | 78/100 | v0.2.0; pending isolated agent tests |
| 4 | `localeats-growth-marketing` | 54/100 | 78/100 | v0.2.0; pending isolated agent tests |
| 5 | `localeats-ux-review` | 69/100 | 79/100 | v0.2.0; pending isolated agent tests and real user/device validation |
| 6 | `localeats-engineering-delivery` | 69/100 | 82/100 | v0.2.0; 25 evals defined, pending isolated agent tests |
| 7 | `localeats-pickup-launch` | 69/100 | 84/100 | v0.2.0; 26 evals defined, pending isolated agent tests |
| 8 | `localeats-merchant-pickup` | 68/100 | 85/100 | v0.2.0; 25 evals defined, pending isolated agent tests |

## Execution status

- Evaluation specifications in the aggregate catalogue: **171**.
- Fresh isolated agent executions: **0**.
- With-skill versus no-skill comparative runs: **0**.
- Real user studies, accessibility audits, physical-device tests, actual Production pickup transactions and physical payment/handover tests: not performed as part of this skill-authoring review.

Do not call the skills performance-certified until these tests are run and outputs are graded with assertion-level evidence.

## Skill 8 — Merchant Pickup

- Original v0.1.0 critical specification assessment: **68/100**.
- Revised v0.2.0 provisional specification assessment: **85/100**.
- Main additions: explicit merchant identity/account-switch boundaries; effective availability and independent gates; persisted pickup classification; concrete lifecycle; physical-payment attestation versus bank/terminal proof; exact same-command retry and command-receipt validation; push/inbox/print truth; task sizing; and external API/Production verification boundaries.
- Evaluation suite: **25 scenarios**; isolated agent execution remains outstanding.
- Merchant repository source was inspected on `main`; the collection snapshot alone was revised. No application repository was edited, deployed or activated.
