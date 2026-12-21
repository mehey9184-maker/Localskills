# Growth & Marketing — Critical Quality Review

**Version:** 0.2.0  
**Review date:** 2026-12-22  
**Status:** Revised specification; runtime performance not certified

## Withdrawn rating

The earlier 92/100 and subsequent 86/100 assessments are withdrawn. On adversarial review, v0.1.0 is assessed at **54/100**. Its core weakness was that it described useful sales and campaign activities without sufficiently protecting marketplace liquidity, actual contribution economics, incrementality, customer consent and operational readiness.

## Revised specification assessment

**Provisional v0.2.0: 78/100.** This is a manual review of the instruction specification, not a model task-success percentage, legal compliance assessment or measured cost reduction.

| Dimension | Score | Remaining concern |
|---|---:|---|
| Trigger and scope | 9/10 | Real clients may still choose this skill incorrectly; activation has not been tested. |
| LocalEats grounding | 12/15 | Live merchant supply, customer demand and feature state must be checked at use time. |
| Workflow actionability | 12/15 | Workflows need testing with real low-budget campaigns and actual merchant conversations. |
| Evidence and measurement | 9/10 | Attribution and economics depend on data LocalEats may not currently collect reliably. |
| Safety, consent and rights | 13/15 | Guidance is conservative but does not replace privacy/legal review or actual consent systems. |
| Verification and completion | 10/15 | No campaign execution, CRM integration or live conversion reconciliation was tested. |
| Modularity and efficiency | 7/10 | LocalEats-specific instructions are still fairly comprehensive; measure context use in clients. |
| Evaluation design | 6/10 | Twenty scenarios are more representative but are unexecuted and require human grading rubrics. |
| **Total** | **78/100** | **Provisional only** |

## Principal v0.1.0 defects

1. Merchant sales was better developed than customer acquisition.
2. No explicit two-sided marketplace/local-density readiness gate.
3. Funnel stages could be named but not robustly tied to activation and retention.
4. QR, last-click and attributed conversions could be mistaken for causal impact.
5. GMV, merchant takings, platform revenue and LocalEats cash could be confused.
6. Budget caps and success thresholds could be invented when the owner had not approved them.
7. Promotions lacked a sufficient funding, margin, redemption, fraud and capacity gate.
8. Electronic direct marketing, opt-outs, customer-list reuse and content rights were under-specified.
9. A campaign could be promoted even when ordering was disabled or merchant fulfilment unreliable.
10. Only three evaluation cases existed.

## Changes in v0.2.0

- Split merchant and customer funnels and made neighbourhood-level supply/demand balance explicit.
- Added service/readiness gates before demand generation.
- Distinguished reach, acquisition, activation, retention, GMV, platform revenue, cash and contribution.
- Added CAC definitions and restrictions on ROAS/profitability claims.
- Added attributed-versus-incremental measurement and small-sample limitations.
- Made zero-spend / no-approved-budget the default; no implied ad purchases.
- Added promotion unit economics handoff, POPIA/direct-marketing caution, opt-out controls and media-rights checks.
- Removed unnecessary dependency on the Intelligence skill's shared product-context reference so the specialist works when installed alone.
- Added 20 evaluation specifications.

## Remaining gaps

- The actual LocalEats CRM/consent record, suppression workflow and analytics events have not been inspected end-to-end.
- No current verified acquisition/retention baseline, campaign spend ledger, merchant servicing cost or platform contribution data has been supplied. The skill must not pretend these exist.
- Multilingual public copy needs native-speaker review.
- Rights/licence and direct-marketing instructions are safeguards, not legal certification.
- No campaign was run, no money was spent and no merchants/customers were contacted during this review.

## Tests actually performed

- Skill metadata and line-limit validation.
- Evaluation JSON syntax, per-skill unique IDs and aggregate inclusion.
- Local collection structural validation and ZIP integrity.
- Manual review of current `LocalEats-Dashboard.2/.agents/product-marketing.md`, Customer `AGENTS.md` and canonical idea register as retrieved from their current `main` branches on 2026-12-22. Those docs themselves include November 2026 last-updated/decision dates and mutable status claims; they must be rechecked when used.

**Not performed:** independent agent executions, campaign or sales outcomes, POPIA compliance audit, live analytics reconciliation, attribution test, real merchant/customer contact, or measurement of time/token/cost savings.

## Release position

Suitable for owner review and isolated skill evaluation. Not performance-certified and not authority to launch a campaign, contact people, use personal data, publish content or spend money.
