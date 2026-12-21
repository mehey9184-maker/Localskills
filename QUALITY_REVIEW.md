# Customer Pickup Launch — Critical Quality Review

**Version:** 0.2.0  
**Review date:** 2026-12-22  
**Status:** Revised specification; runtime performance and launch readiness are not certified.

## Withdrawn score and retrospective assessment

The previous score was not based on a sufficiently adversarial, scenario-rich assessment and is withdrawn. A line-by-line review of the original 0.1.0 skill assesses it at **69/100**. It had meaningful safety boundaries: pickup-only scope, no Production side effects, no ordinary test orders, preserved UI, server-price expectations and truthful reporting. It was not an empty or fundamentally unsafe document.

Its weaknesses were operational precision and coverage:

1. “Never create a real order while testing” did not distinguish ordinary QA from a separately approved real customer pilot. It could prevent a legitimate pilot while the separate approval sentence could be misread as permitting one during QA.
2. “Use an isolated Preview only when allowed” did not explain how to prove isolation. Preview deployments can target Production databases/auth/API services.
3. It named the client ordering flag but did not require a current inventory of the independent client, API, merchant-availability and server-side shop/customer admission controls.
4. It did not define a sufficiently explicit authoritative source hierarchy for conflicts between current instructions, historical docs, current code, API contracts and deployed state.
5. Idempotency was mentioned, but ambiguous network outcomes, same-key/same-intent retry and replay verification were not operationally specified.
6. Quote fingerprint and consent freshness, read-only quote guarantees, and the distinction between quoted amount, selected payment method, confirmed payment and collected order were not fully testable.
7. Merchant ownership, revisioned commands and durable receipts were described but not converted into a full cross-repository acceptance contract.
8. It relied on a sequential audit workflow even for small tasks and did not define useful task sizing or specialist handoffs.
9. Its pass/fail gates were sensible but lacked a concrete PASS/FAIL/NOT VERIFIED matrix and explicit critical blockers.
10. Only three evaluation scenarios existed.

## Revised assessment

**Provisional v0.2.0: 84/100.** This is a manual assessment of written instructions only. It is not an AI success rate, a pickup launch approval, a security audit or proof that a production pilot is safe.

| Dimension | Score | Remaining concern |
|---|---:|---|
| Trigger and scope | 9/10 | Automatic skill routing has not been tested in target clients. |
| LocalEats grounding and evidence | 13/15 | Current live environment, schema and merchant/shop readiness still require fresh verification at use time. |
| Workflow actionability | 13/15 | Cross-repository process needs real task execution to validate efficiency. |
| Evidence integrity | 9/10 | Dated documents and branch/production mismatches remain a persistent risk. |
| Safety and authority | 14/15 | The pilot gates are clearer but must be tested under real deployment permissions. |
| Verification/completion | 13/15 | 24 cases are defined but unexecuted; real-device and controlled integration work remain. |
| Modularity/context efficiency | 8/10 | Depends on Engineering Delivery and Merchant Pickup handoffs remaining precise. |
| Evaluation design | 5/10 | Scenarios are broader but have no observed results or measured cost/time data. |
| **Total** | **84/100** | **Provisional specification assessment only** |

## Changes in v0.2.0

- Added quick-question, bounded-defect and full cross-system review modes.
- Clarified owner policy versus code evidence and dated source precedence.
- Added exact Preview-isolation verification and independent gate inventory.
- Explicitly separated ordinary QA (never real orders) from a separately authorised live customer pilot.
- Expanded the pickup invariants for GPS/radius, shop/menu readiness, server price, read-only quote, quote fingerprint/consent and payment/handover truth.
- Specified same-idempotency-key/same-intent recovery for ambiguous outcomes.
- Added merchant ownership, expected revision, durable event/receipt, inbox/history and push best-effort rules.
- Added fail-closed legacy-route compatibility checks, exact-SHA CI evidence, PASS/FAIL/NOT VERIFIED matrix, stop conditions and specialist handoffs.
- Expanded evaluation specifications from 3 to 26.
- Updated the source note with the source repository path and current source blob SHA; the original application repository was not modified.

## Tests actually performed during this review

- Retrieved and compared the repository-local Customer pickup skill on `main` with the pre-review collection snapshot; they matched.
- Inspected current Customer `AGENTS.md`, the current functionality documentation, `package.json`, `src/services/customerPickup.ts`, `src/services/pickupMapping.ts`, `src/pickup/client.ts`, `server.ts`, `legacyOrderGuards.ts` and existing pickup regression tests.
- Inspected current Merchant/API `AGENTS.md`, `package.json`, nested `localeats-api/package.json`, pickup service/route/write gate, compatibility documentation, current release/activation notes and API negative tests.
- Confirmed different Customer, Merchant and nested API test/build scripts; the skill now requires command discovery per package.
- Defined 26 evaluation cases with observable assertions.

**Not performed:** no clean isolated agent executions; no Customer/Service code was changed; no tests or builds were run in the application repositories; no database/SQL migration test, penetration test, hosted Preview write, real order, payment, merchant handover, GPS/FCM device test or Production release was conducted as part of this skill review.

## Release position

Suitable for owner review and later isolated skill testing. Not performance-certified and not a launch approval. A real customer pilot remains a separate, explicitly authorised live operation. The collection copy is not written back to `LocalEats-app`; the source application skill remains the repository-local authority for work inside that app.
