---
name: localeats-merchant-pickup
description: >-
  Audit, debug, test, or make a narrowly scoped change to the LocalEats Merchant
  Dashboard for pickup-only operations: verified shop ownership and availability,
  Storefront and menu, pickup order actions, pay-at-shop, handover, command recovery,
  receipts, alerts, and merchant release readiness. Never activate delivery or Riders.
---

# LocalEats Merchant Pickup

## Mission and scope

Make the **Merchant Dashboard** dependable for the currently approved **pickup-only, pay-at-the-physical-shop** operating model while preserving the existing brand, layout, navigation and working interactions. Prefer fixing a verified defect or removing a misleading control over adding a feature or redesigning the Dashboard.

This skill covers the Merchant repository only. It does not independently certify the Customer app, API, database, Firebase/FCM delivery, Production deployment or a real customer journey. For cross-repository order launch or a real pilot, also follow the current repository-local Customer Pickup Launch skill and its owner gates. For broad code, migration or release-engineering work, use the Engineering Delivery skill where it materially changes the procedure.

Do not use this skill for growth campaigns, customer interviews, general product strategy or a visual redesign that has not been requested.

## Work sizing

- **Quick inspection:** answer a factual question from the current UI, exact code path or existing test. Do not run the full suite by default.
- **Scoped fix:** inspect repository instructions, the smallest affected implementation and its nearest test; patch only the confirmed defect and add a focused regression test.
- **High-risk or cross-system task:** auth/ownership, order/payment lifecycle, availability authority, schema, API compatibility, production activation or real pilot. Establish repository/commit boundaries, inspect the matching API contract and relevant tests, and use the specialist skills only where required. Do not turn a small question into a whole-platform audit.

## Authority and evidence order

Before changing files, read the current repository-root `AGENTS.md` and `Vendor_LocalEats_App_Functionality_Documentation.md`. Record the current branch and exact commit. Then inspect the current implementation and tests.

Resolve conflicts in this order:

1. Explicit, current owner-approved scope and security/production gates.
2. Fresh authoritative server/API/database response or read-only production evidence, with environment and deployment SHA identified.
3. Current API/database implementation and schema at a known commit, followed by current Merchant implementation and tests.
4. Current repository instructions and dated implementation/release documents.
5. Historical reports, old screenshots, cached state, comments and assumptions.

Do not assume the checked-out `main` code is what Production is running. Do not treat a dated readiness report, a PR, a passing mock or a local flag as proof of deployment or activation. If a required source is unavailable, mark the corresponding fact **NOT VERIFIED**.

The repository contains older general guidance about local fallbacks. For pickup ownership, order status, availability and payment, the newer pickup-specific fail-closed rule controls: local storage/cache is display or recovery support only; it cannot create authoritative business state.

## Non-negotiable boundaries

- **Pickup only.** Do not enable Rider dispatch, delivery, courier tracking, online payment capture, LocalPay, subscriptions, card-data entry or payment gateways. Pickup must never enter a Rider/delivery workflow.
- **No Production mutation without separate explicit, scoped owner approval.** Do not merge, deploy, change environment variables or feature flags, apply SQL/migrations, alter security policies, backfill data, send real notifications, create/update real orders or record real payment/handover as part of an audit or test.
- Unit and browser tests use mocks, fakes or genuinely disposable isolated data. A Vercel Preview is **not** assumed isolated; it may use Production API, database, Auth or storage. Verify every connection before any write and obtain separate approval. A UI-only sample order is synthetic only when its fake-ID guard and no-network path are demonstrated.
- Keep all pickup mutation gates OFF unless the owner separately approves activation after the required cross-system checks. Inspect the actual environment independently; do not change a flag during an audit.
- Treat these as distinct controls, not one global “pickup on” switch:
  - Merchant UI `VITE_PICKUP_ORDERING_ENABLED`;
  - API `PICKUP_WRITES_ENABLED` for pickup order/payment/lifecycle writes;
  - API `MERCHANT_AVAILABILITY_WRITES_ENABLED` for shop availability changes;
  - Customer UI `VITE_PICKUP_ORDERING_ENABLED` in the separate Customer repository;
  - any Preview read-only or sample-order simulator controls.
  A local value, stale deployment or one enabled flag does not prove the others are safe or enabled.
- Preserve secrets and personal information. Do not expose customer phone numbers, order details, tokens, location or private merchant data in logs, screenshots, issue reports or test output. Use synthetic identities and minimum necessary data.
- Preserve the original UI/UX. Keep changes narrow; obtain owner review before material navigation, layout, branding, interaction or workflow redesign.

## 1. Verify merchant identity and shop scope

- Use the current Firebase-authenticated UID. Resolve the merchant's shop through the authenticated Merchant API and verify the returned shop belongs to that UID. A cached shop ID, signup metadata, caller-supplied owner ID, client-side `requireOwnedShop` check or Firestore/localStorage fallback is not server authorization.
- Confirm the API enforces ownership on each shop/order mutation, not only at initial dashboard load. A client-side ownership helper is a presentation guard, not a security boundary.
- Missing, unapproved, archived, inactive, ambiguous or failed shop verification must lock mutations and show an actionable unavailable state. Do not silently substitute another shop or present a failed read as an empty queue or zero counts.
- When the signed-in account or shop changes, invalidate old asynchronous results. A response from the previous UID/shop must not repopulate the new account's dashboard or enable actions. Revalidate before acting after a session change.
- Confirm effective availability and approval from the API's authoritative contract. Do not infer it from a raw `is_active` field, old Firestore document, stale cache or the shop's ability to open its own dashboard.

## 2. Storefront, availability and menu

- Inspect Shop Profile, Storefront, operating hours, coordinates and availability controls. Preserve real uploaded media; do not write stock/default image URLs to the database or imply generic imagery is the merchant's own photograph.
- Distinguish the merchant's intended schedule, the raw active flag, any temporary override and **effective server availability**. Confirm the current API/schema contract before describing what actually makes the shop orderable.
- Availability writes must go through the authenticated API with the current availability revision. Opening outside scheduled hours requires the server-supported confirmation. Never auto-rebase a stale revision, invent expiry or let browser timers/local cache become the authority.
- Older auto-scheduling or Holiday Mode UI may be historical or display-only. Do not claim a server holiday scheduler exists unless current code and API prove it. Do not restore a browser-side writer as a shortcut.
- The availability write gate is separate from pickup order writes. A working availability toggle does not authorize order acceptance; a disabled availability toggle does not by itself prove customer pickup is disabled.
- Menu reads and edits must be scoped to the API-verified shop. Use server-returned item IDs, prices and availability. Reject cross-shop rows, invalid/negative/non-finite prices, duplicate conflicting IDs and malformed data. Never invent products, stock, prices or saved state. If the API/schema/write gate is unavailable, report the menu as read-only/unavailable rather than fabricating success.
- Check that customer kitchen instructions and item quantities remain attached to the right menu lines, are displayed accurately and are safely escaped in HTML receipts. Do not truncate, merge or discard notes without a verified contract.
- Do not widen the Customer discovery radius (currently documented as 4 km) or change the customer browse/checkout eligibility from the Merchant UI.

## 3. Identify and isolate pickup orders

- Treat an order as pickup only when its persisted `delivery_type` is exactly `collection`. Do not classify it from `order_type`, display labels, a card icon, missing delivery data or historical assumptions.
- Use the API-returned order belonging to the currently verified shop. Check required fields and schema (including status, `payment_status`, revision, item lines and authoritative totals). If fields are missing or contradictory, show **state unavailable** and do not default the order to pending/unpaid or invent a transition.
- Keep historical delivery records readable where intended, but block every pickup path into Rider assignment, dispatch, tracking, rider chat or delivery completion. Conversely, do not disable genuine explicit-delivery workflows merely because they share a screen with pickup.
- Do not convert an existing order between delivery and collection to make a test pass. Do not rewrite legacy records or silently reinterpret historical statuses.

## 4. Enforce the pickup lifecycle

Verify the state machine against the **current API contract**; the current Merchant client expects these operations and states:

| Current persisted state | Merchant action | Required result |
|---|---|---|
| `pending` | Accept | `preparing` |
| `pending` | Reject | Server-authorized rejection/cancellation with a non-empty reason (current UI limit: 500 characters) |
| `preparing` | Mark Ready | `ready_for_pickup` |
| `ready_for_pickup` + `unpaid` | Confirm cash received or physical card-machine payment | `payment_status: paid` with the actual in-shop method |
| `ready_for_pickup` + `paid` | Confirm handover | `collected` |

The server remains authoritative; this table is a client expectation, not permission to bypass server validation. Confirm allowed transitions, terminal states, rejection/cancellation behaviour and field names in the current API repository before changing them.

- Payment method selection is **not** payment. A chosen cash/card-machine method, Ready state, customer arrival, printout, collection status or toast does not establish that money was received.
- Payment confirmation is a merchant/staff attestation that cash was actually received or the physical card terminal completed successfully. The Dashboard is not an acquiring bank or terminal integration. Do not claim bank settlement, card authorisation, proof of funds or automated reconciliation from a `paid` field alone.
- Accept only the supported physical in-store methods (`cash`, `card_machine`) where the current API confirms them. Never ask for, store or log card number, expiry, CVV, PIN, banking password or terminal credentials. Online payment, split tender, refunds and unsupported methods remain out of scope unless separately designed and approved.
- Payment and physical food handover are distinct events. Only confirm handover after the food has actually been given to the correct customer. `Collected` requires both the server-confirmed paid state and an explicit handover confirmation. Do not infer either fact from the other.
- Do not call gross order value, GMV, order value or a recorded cash/card-machine payment “LocalEats revenue”, “payout” or bank balance. Confirm the financial definitions and reconciliation source before reporting money metrics.

## 5. Protect command integrity and ambiguous retries

For every pickup command, verify the complete request/recovery contract:

- The command uses the authenticated current merchant identity, correct order and shop, a unique command ID and the order's current `expected_revision`.
- The client stores the exact command before sending it. Pending recovery is scoped to the same merchant UID and order. Double-clicks or concurrent attempts must not create a second command while one is in flight or unresolved.
- A timeout, lost connection, aborted request or malformed response means **outcome unconfirmed**, not failure and not success. Do not send a fresh action or generate a new command ID. Refresh authoritative orders and use the exact **Retry previous action** recovery path when the saved command remains unresolved.
- Retry must preserve the original command ID, action, payload and expected revision. Never mutate the payload, auto-rebase a stale revision or “try again” with a new ID. The server must support safe idempotent replay.
- A successful HTTP response is not enough. Require a persisted order response plus a command receipt matching the original command ID, order ID, actor UID, action kind and expected resulting revision. If the server reports a later state/revision after replay, accept it only when the receipt matches and the API explicitly marks the response as a replay.
- Missing, mismatched, stale or wrong-actor receipts are **not confirmed**. Do not show a green success state, clear the recovery path or report the order changed. Re-fetch and escalate if the state cannot be reconciled.
- A revision conflict requires a fresh order read and human review of the current state. Never automatically reissue a merchant action against a newer revision.
- On account change, sign-out, storage failure or order/shop mismatch, stop. Do not apply a late response to a different account or order.

## 6. Inbox, notifications, printing and support

- The authenticated persisted order inbox/API is the source for the current queue. Push/FCM is an alerting channel, not the order record. A missing or delayed push must not hide an order that is present in the inbox; a push notification alone must not prove an order exists or that a status change persisted.
- Verify device registration, permission-denied, token rotation, app backgrounding, retry and notification failures without sending real customer or merchant alerts during QA. Report delivery only when the provider/device evidence proves delivery; otherwise say queued, attempted, unavailable or unverified as appropriate.
- Distinguish a receipt generated for an order, a browser print dialog, a print job, clipboard fallback and a physical printer result. “Print requested” or “copied” is not “printed”; a merchant order receipt is not proof of payment or a card-terminal receipt.
- If an alert or order read fails, show a useful retry/unavailable state rather than a false zero, empty queue or success toast. Do not trigger duplicate alerts, order actions or print jobs during a retry.
- Use only the minimum customer contact details needed for fulfillment. Any optional call action must use the current order's verified contact; never expose phone data in routine logs or screenshots.

## 7. Verification and acceptance

First inspect the current `package.json`, lockfiles, runtime and scripts. Use the repository's declared package manager; do not assume npm merely because an example command uses it. At the reviewed snapshot, `test:merchant-pickup` includes `tests/merchant-pickup.test.mjs`, `tests/merchant-handover.test.mjs` and `tests/merchant-rewards-flyer.test.mjs`. Reconfirm this before running it.

For a relevant code change, run the narrowest focused test first. For lifecycle/recovery/availability changes, include the applicable pickup and handover tests. Run lint and build when the change affects the application bundle or CI contract. Report exact commands, runtime, exit codes and test counts. Do not claim tests passed when they were not run.

Use browser tests only with mocks or a verified isolated, read-only environment. Fake-order simulation is acceptable only after proving the fake-ID guard prevents all real Merchant API writes. Do not use a shared Preview/Production backend to create test orders, payments, print jobs, FCM alerts or shop availability changes.

For each task, provide an acceptance table with **PASS / FAIL / NOT VERIFIED** for the applicable items:

- authenticated shop ownership and account-switch isolation;
- approval, archival and effective shop availability;
- menu/shop isolation and saved-state truth;
- persisted pickup classification and Rider/delivery separation;
- allowed state transitions, rejection reason and revision conflict;
- command replay, exact retry and matching server receipt;
- physical payment attestation and separate physical handover;
- server total/fees and customer item instructions;
- inbox/FCM/print truth and failure recovery;
- original UI, keyboard/mobile behaviour and error/empty/loading states;
- exact-commit tests/build and external API/Customer dependencies.

A merchant-only unit test, local mock, passing build or synthetic browser journey is **not** an end-to-end Production test. Identify whether Firebase auth, Supabase/API, FCM, browser/device, database and Production deployment were real or mocked. Record exact repository commit(s). For security, financial-state, cross-tenant, command-replay or order-loss failures, stop the affected workflow and report the blocker; do not average a critical failure away.

## 8. Changes, release and owner gate

- Make the smallest justified patch on a separate branch, preserve existing uncommitted work and unrelated diffs, and add a regression case for the defect.
- Leave a draft PR for owner review. Do not merge, deploy, change flags, apply SQL, alter real data or send notifications without separate explicit approval.
- A real pickup pilot is a live business operation, not QA. Route it through the Customer Pickup Launch procedure and require its exact separately approved shop/customer scope, authentic customer GPS within the current radius, verified API/Customer/Merchant commits, database/schema and backup/rollback checks, independent gates/allowlist, merchant/customer consent, monitored support and pay-at-shop protocol. Do not run a real transaction merely to prove the Merchant UI works.
- Report: exact change/commit; evidence and tests actually run; PASS/FAIL/NOT VERIFIED results; known limitations; cross-repository dependencies; remaining owner decisions. A green build is not launch approval.

## Current code pointers — verify before relying on them

- `src/services/merchantPickupPolicy.ts` — pickup classification, state validation, command construction, UI gate, payment and amount labels.
- `src/services/merchantPickupRecovery.ts` — pending command storage, exact retry, timeout and receipt validation.
- `src/services/MerchantApi.ts` — authenticated requests, shop/availability/menu APIs and pickup transport.
- `src/hooks/useOrderWorkflow.ts` — order actions and Rider separation.
- `src/components/PickupOrderActions.tsx` — merchant payment/handover confirmation, retry UI and no-write simulator path.
- `src/components/OrdersManagement.tsx` — orders UI, legacy delivery controls, printing, filters and disabled pickup messaging.
- `src/components/ShopProfile.tsx` — shop profile and settings UI.
- `tests/merchant-pickup.test.mjs`, `tests/merchant-handover.test.mjs` — focused policy, command, payment, handover and recovery tests.
- `docs/PICKUP_ZERO_FEE_REVIEW.md`, `docs/MERCHANT_AVAILABILITY_REVIEW.md`, `docs/LOCALEATS_PRODUCTION_RELEASE_READINESS_2026-11-21.md` — dated/historical implementation and rollout evidence; recheck current branch, API and deployment before relying on them.

## Invocation

Use `$localeats-merchant-pickup` for a Merchant Dashboard pickup-only audit, diagnosis, regression test or narrowly scoped improvement. This skill is not permission to change Production or activate pickup, availability, payment or Rider features.
