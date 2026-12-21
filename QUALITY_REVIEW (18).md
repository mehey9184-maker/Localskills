# Critical quality review — Merchant Pickup

Review date: 2026-12-22  
Source: `mehey9184-maker/LocalEats-Dashboard.2`, `main`  
Original skill blob: `607d8f779a607b8ce2b2e0d7f382857e2e7cbc06`

## Score

- Original v0.1.0: **68/100** (retrospective specification assessment).
- Revised v0.2.0: **85/100 provisional** (written specification only).

These are manual assessments against the collection rubric. They are not model success rates, runtime safety guarantees or task-success percentages.

## Why the original lost points

The original had good pickup-only scope, a strong no-Production-mutation rule, a correct fail-closed direction for payment and shop authority, and useful repository pointers. It was still too generic in several high-risk places:

1. It said to verify idempotency and receipts but did not define the exact merchant-side command contract, timeout behaviour, receipt matching, or the requirement to replay the same command rather than submit a new one.
2. It did not clearly distinguish a staff attestation that physical payment was received from actual card-terminal authorisation, bank settlement or financial reconciliation.
3. It did not spell out account-switch races, the limitations of client-side ownership checks, or the distinction between raw shop active state and effective server availability.
4. It grouped push, inbox, printing and receipts together without defining what each channel can prove.
5. It did not inventory the independent Customer, Merchant, API order-write and API availability gates; nor did it make mock-versus-real evidence explicit enough.
6. Its three evaluations were inadequate for a Merchant workflow whose failures can lose orders, expose another shop's data or misstate payment/handover.
7. It prescribed `npm run ...` without requiring package-manager/lockfile discovery and did not provide a concise task-sizing path.

## Evidence recovered from current Merchant main

The current source confirms the skill can be made more concrete:

- `merchantPickupPolicy.ts` classifies pickup only from persisted `delivery_type === "collection"`, validates status/payment/revision shape and requires payment before collected.
- `pickupCommand` carries a unique command ID and expected revision; physical payment is restricted to `cash` or `card_machine`, and collection requires explicit handover confirmation.
- `merchantPickupRecovery.ts` saves the pending command in session storage scoped by merchant UID/order, preserves the exact command on ambiguous timeout and requires a command receipt matching command ID, order, actor UID, action kind and revision before returning confirmed state.
- `PickupOrderActions.tsx` separates unpaid Ready, physical payment, Paid/awaiting handover and Collected states; it has a fake-order simulator guard and an explicit retry path.
- `useOrderWorkflow.ts` refuses Rider dispatch unless the persisted order is explicit `delivery`.
- Current `test:merchant-pickup` runs `merchant-pickup.test.mjs`, `merchant-handover.test.mjs` and `merchant-rewards-flyer.test.mjs` through the Node test runner at the reviewed commit.
- `AGENTS.md` and dated docs describe separately gated availability, pickup writes, Preview isolation and legacy UI. These are dated source records, not proof of current deployed settings.

The source review does **not** independently prove live API behaviour, current Production feature-flag values, actual FCM delivery, physical payment, real handover, or full Customer→API→Merchant E2E. Those remain explicit verification gates.

## Revised specification changes

v0.2.0 adds task sizing; a source-authority order; separate feature-gate inventory; account/shop switching and ownership boundaries; effective availability and revision rules; strict persisted pickup classification; explicit lifecycle table; payment-attestation versus bank/terminal facts; same-command retry and exact receipt semantics; push/inbox/print proof boundaries; package-manager discovery; acceptance matrix; and 25 targeted evaluations.

## Remaining limitations

- No isolated agent-session evaluations have been run.
- No with-skill/no-skill comparison or time/cost benchmark has been performed.
- No current API repository or deployed Production source was independently fetched and pinned in this review; Merchant/API claims beyond the client contract remain NOT VERIFIED.
- No real Customer sign-in, live order, FCM delivery, cash/card terminal event or physical handover was tested.
- No Production mutation, deployment, schema application or application-repository edit was performed.

**Conclusion:** v0.2.0 is materially more testable and precise than v0.1.0, but remains a specification revision awaiting clean-session evaluation and external contract verification.
