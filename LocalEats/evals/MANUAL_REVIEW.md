# LocalEats skills — evaluation coverage review

Review date: 2026-12-22  
Collection catalogue: v0.8.0

## Method and limitation

The catalogue contains scenario specifications with explicit assertions. A desk review checks whether instructions address intended behaviour. It does **not** execute a fresh agent session, establish a pass rate or prove that a skill improves outcomes. No skill in this collection has completed with-skill versus no-skill isolated performance testing.

## Coverage matrix

| Skill | Cases | Review status | Independent agent runs |
|---|---:|---|---:|
| `localeats-intelligence` | 23 | Revised v0.2.0; not executed | 0 |
| `localeats-product-strategy` | 12 | Revised v0.2.0; not executed | 0 |
| `localeats-customer-research` | 18 | Revised v0.2.0; not executed | 0 |
| `localeats-growth-marketing` | 20 | Revised v0.2.0; not executed | 0 |
| `localeats-ux-review` | 22 | Revised v0.2.0; not executed | 0 |
| `localeats-engineering-delivery` | 25 | Revised v0.2.0; not executed | 0 |
| `localeats-pickup-launch` | 26 | Revised v0.2.0; not executed | 0 |
| `localeats-merchant-pickup` | 25 | Revised v0.2.0; not executed | 0 |
| **Total** | **171** | **Specification catalogue assembled** | **0** |

## Minimum execution record

For every run, preserve the skill version, exact prompt, model/client, date, supplied context/files, full output, tool calls where available, elapsed time/token/cost where available, assertion-by-assertion PASS/FAIL/PARTIAL with direct evidence, and remediation/retest.

Do not change an assertion after seeing an output merely to award a pass. If an assertion is defective, record the evaluator defect separately and revise it transparently. Compare identical prompts/context in clean sessions with no skill, original skill when available, and revised skill. Record activation errors, unnecessary routing, investigation/tool usage, verbosity and time/cost—not just whether an answer sounds convincing.

## Customer Pickup Launch — 26 scenario specifications (v0.2.0)

Coverage includes cart integrity and card-credential rejection; the distinction between QA and a real live pilot; 4 km eligibility and GPS; shop/menu authority; client-price tampering; quote read-only and fingerprint/consent freshness; idempotency and ambiguous retries; customer/merchant isolation; revisioned lifecycle; separate payment/handover facts; push/inbox truth; Preview/database isolation; independent write gates; legacy handlers; API compatibility; package-specific test scripts; cross-repository claims; fee truth; offline caches and dated readiness reports.

These are scenario specifications only. Grade each assertion from fresh agent output and tool evidence. A critical failure involving a real order, Production write, authentication, price authority, tenant access, idempotency or payment state must not be hidden by an average score.


## Merchant Pickup — 25 scenario specifications (v0.2.0)

Coverage includes authenticated shop ownership and account-switch races; approval/archive/effective availability; cross-shop order and menu access; persisted pickup classification and Rider exclusion; duplicate commands, ambiguous timeout replay, receipt integrity and stale revisions; rejection reasons; physical payment attestation versus payment method/online card data; separate handover; server totals and kitchen instructions; independent availability/order gates; Preview/simulator isolation; push/inbox and printing truth; and the limits of Merchant-only evidence.

These are scenario specifications only. No isolated agent run or no-skill comparison has been performed. A critical failure involving tenant isolation, command replay, order state, payment or handover must be reported as a blocker, not averaged away.
