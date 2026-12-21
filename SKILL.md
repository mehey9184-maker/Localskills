---
name: localeats-pickup-launch
description: >-
  Reviews, tests and prepares the LocalEats customer pickup journey from shop discovery
  through authoritative quote, customer submission, merchant acceptance, payment-at-shop
  and collection. Use for pickup-specific launch readiness or defects spanning the
  customer app and pickup API. Do not use for delivery/rider development or unrelated
  product work.
---

# LocalEats Customer Pickup Launch

**Specification version:** 0.2.0  
**Purpose:** protect the real customer pickup journey and prevent false launch-readiness claims.

## Mission and scope

Assess or improve the customer pickup journey only: public shop discovery, genuine location, shop/menu eligibility, cart, read-only quote, customer consent, order submission, customer order history, merchant order handling, payment confirmation and collection.

This skill is for a pickup-specific task. It is not a general project coordinator. Do not run a full launch audit for a narrow question or one bounded defect. Do not use it to design delivery, rider dispatch, courier tracking, online card processing, subscriptions, rewards or unrelated product features.

The near-term product direction documented in the project is pickup-first, with payment at the physical shop. Recheck current owner decisions and implementation before relying on any dated statement. A long-term idea, retained legacy code, old API route, draft PR or mockup is not approval to introduce a capability.

## Authority, sources and conflicts

This package is a snapshot. For work in the Customer repository, the current checked-out repository-local `.agents/skills/localeats-pickup-launch/SKILL.md`, root `AGENTS.md`, and current `LocalEats_App_Functionality_Documentation.md` take precedence over this copy when they have been updated. For API and Merchant work, inspect the current `LocalEats-Dashboard.2` repository instructions and its `localeats-api` package. Never claim that Customer-only evidence proves API or Merchant behaviour.

Separate **policy authority** from **implementation evidence**:

1. The owner's current, explicit instruction defines the requested task and any specific approval. It does not silently waive security, legal, privacy or platform constraints.
2. Current repository instructions, explicit owner decisions and canonical product/launch registers define intended scope and approval boundaries. Identify dated or superseded text; do not treat historical sections as current policy.
3. Current checked-out source, API contracts, database migrations/functions, tests and CI on the exact commit show what the code currently does. Code does not become approved merely because it exists.
4. Current deployment records and read-only environment evidence show what is deployed. A green Preview, old report, open PR or `READY` label does not prove Production state.
5. Old branches, screenshots, exported notes, mocks and remembered facts are supporting context only.

When intended policy and actual code disagree, do not choose one silently. Record the intended rule, observed implementation and resulting defect/blocker. If sources are stale or inaccessible, state the unknown and stop any conclusion that depends on it.

## Hard boundaries

- **Pickup only.** Do not implement or activate delivery, rider assignment, courier tracking, delivery pricing, online payment, wallet or subscriptions as part of this skill. Preserve historical/legacy files unless a separately approved task calls for a change.
- **No normal QA orders.** Never create, cancel, pay for or collect a real customer order as a software test. Use mocks, emulators, disposable databases or a verified isolated test environment. A real customer pilot is not QA; it is a live business operation and requires the separate approval process below.
- **No implicit production authority.** This skill never grants permission to merge, deploy, change Production variables, enable writes, apply a migration, alter security rules, mutate real business data or send live notifications.
- **No assumption that Preview is isolated.** Vercel Preview can be connected to Production services. Before any test that could write, prove the exact Customer/Merchant/API deployment, Firebase project, database project, storage target, API origin, service identity and server-side controls. If any are unknown or shared with Production, perform read-only checks only.
- **Never bypass server authority.** Client state, local storage, cached menus, URL parameters, caller-supplied `user_id`, screenshots, test fixtures and UI labels cannot authorize a shop, quote, payment, order transition or collection.
- **Keep independent gates independent.** Discover the current client, API, Merchant availability and any shop/customer allowlist controls from current source and environment configuration. Known names have included `VITE_PICKUP_ORDERING_ENABLED`, `PICKUP_WRITES_ENABLED`, `MERCHANT_AVAILABILITY_WRITES_ENABLED` and server-only `PICKUP_TEST_CUSTOMER_UID`; verify whether each still exists and what it protects. Do not reveal secret values or private customer identifiers. Never enable one gate because another is enabled.
- Do not introduce permissive Firestore/RLS policies, browser service-role credentials, fake GPS, fabricated shops/items/prices/hours/ratings, hidden retry queues or local success states.
- Do not expose secrets, auth tokens, customer/merchant personal data, exact private locations or raw production records in logs, screenshots or reports. Redact evidence to the minimum necessary.
- Do not buy services, run Production load tests, perform destructive migrations or change connected infrastructure without explicit approval for that exact action.

## Choose the smallest sufficient workflow

- **Quick question/read-only check:** answer from the smallest relevant source set. State any critical unknown; do not run a full audit.
- **One bounded defect:** inspect the affected customer path and its owning API contract, add a focused regression, and preserve unrelated UI/behaviour.
- **Cross-system defect or launch review:** trace Customer → API/database → Merchant → Customer history/notification and use the acceptance matrix below.

Use `localeats-engineering-delivery` for substantial code changes, architecture, migrations, security engineering, branch/CI/release work. Use `localeats-merchant-pickup` for a Merchant-only workflow audit. Use UX Review for a design/accessibility problem and Customer Research for actual user research. Do not load every specialist for a pickup bug.

## Pickup invariants to verify against current source

1. **Real discovery and eligibility:** shop/menu data is authentic and from the intended public API; no invented coordinate or default GPS. UI may support browse-only discovery when location is absent or a shop is outside the pickup area, but a browseable card is not order eligibility. Verify the current 4 km server rule and test just inside, exactly at, and just outside the boundary (for example 3.99, 4.00 and 4.01 km). The API, not the UI, is authoritative.
2. **Shop and menu readiness:** the server verifies the actual shop ID, approval, archive/active/effective availability and real menu-item ownership/availability. A stale card, historical `is_active` flag, cached menu or successful public read does not establish that a shop can accept an order now.
3. **Cart and price authority:** the client sends canonical shop/item IDs, quantities and allowed customer input—not client-calculated prices. The server checks quantities, duplicate/unsupported items, availability and current prices. Confirm whether current per-item quantity, notes, options and schedule limits are still the same; do not rely on an old numeric limit. Never invent discounts, tips, taxes or fees.
4. **Quote versus order:** quote is a read-only operation and must not create an order, payment record or notification. Quote totals use the documented currency/minor-unit representation and server fingerprint/consent contract. If price, availability, cart, shop, payment method or other fingerprinted intent changes, require a fresh quote and matching consent. A quoted amount is not an order or payment.
5. **Pickup payment:** verify only currently supported pay-at-shop methods. Do not collect card number, CVV, expiry or other card credentials. A selected payment method is not proof of payment. Payment confirmation and physical collection/handover are separate events with separate server evidence.
6. **Identity and tenant isolation:** Customer identity is derived from verified authentication, not a caller-supplied `user_id`. Merchant identity and shop ownership/approval are verified server-side. Test that another customer or another shop's merchant cannot read or mutate the order. Do not reveal full personal details in diagnostics.
7. **Idempotency and ambiguous outcomes:** one logical submission has one idempotency key and one exact intent. On timeout/connection loss, the result may be unknown. Preserve the original key and payload, reconcile/retry the same request according to the API contract, and do not create a new key to “try again” until the old outcome is resolved. Replayed responses must be verified against the intended user, shop, amount and payment choice.
8. **Merchant lifecycle:** verify authenticated, shop-scoped commands and expected order revision/concurrency checks. Acceptance/preparing, Ready, rejection/cancellation, payment confirmation and collection are distinct transitions. Require a durable server receipt/event matching the command, order, actor and revision where the contract provides one.
9. **Notifications and history:** push delivery is best-effort transport, not the order's source of truth. A provider failure must not fabricate or undo a persisted state. Verify that an authenticated read/inbox/history can recover the authoritative state and that account changes do not leak the previous account's records.
10. **Legacy routes and compatibility:** old order endpoints, generic mutation aliases and obsolete clients must fail closed before reaching a legacy writer. Do not delete old code blindly; verify the guard and negative tests on the exact API revision. A compatibility cutover that disables creation is not permission to create orders.
11. **Cache and offline:** only explicitly approved, non-sensitive offline reference data may be shown as stale/browse-only. Cached price, availability, approval, GPS distance, consent, payment or order state cannot authorize checkout or a transition.

## Workflow for a substantive task

### 1. Frame and classify

Write one sentence for the user problem and identify the affected journey boundary. Classify the work as read-only review, bounded code change, cross-repository defect, release-readiness review or separately authorised real pilot. Identify whether any proposed step could write data or change infrastructure.

### 2. Establish the checked-out state

In every repository that will be changed, record the branch, exact commit and working-tree state. Preserve uncommitted user changes; do not reset, clean, stash, switch branches over edits or force-push. Inspect each repository/package's current scripts and environment-key **names** rather than assuming commands or values. Re-read mutable launch/production documents and check their dates.

### 3. Trace only the relevant end-to-end path

For a customer quote or submission issue, follow Customer UI/service → pickup client/contract → API route/middleware → pricing/repository/RPC/database and response validation. For merchant transition issues, also follow merchant auth/ownership → inbox/order command → durable event/revision → Customer history/read. Do not inspect every file or repository when a narrower path resolves the question.

### 4. Record the acceptance matrix

For a substantive review, report each relevant area as **PASS**, **FAIL** or **NOT VERIFIED**, with exact evidence and the commit/environment tested:

| Area | Minimum evidence |
|---|---|
| Discovery and GPS | Real or synthetic declared location source; missing/invalid GPS handling; 4 km edge behaviour |
| Shop/menu eligibility | API approval/availability and menu ownership/availability checks |
| Cart and quote | Server price, quote read-only property, fingerprint/consent and changed-price handling |
| Submission | Independent client/API gates, auth, server eligibility, exact idempotency and persistence confirmation |
| Security | Cross-customer and cross-merchant/shop denial; no client authority or secret leakage |
| Merchant lifecycle | Authenticated scoped commands, revision/receipt evidence, separate payment and handover states |
| History/notifications | Durable server state and recoverable authenticated read; push treated as best effort |
| Environment/release | Exact deployment SHA, project/database/auth targets, flags, rollback and owner approval |

Do not average away a critical failure. Any unverified API, ownership, price, idempotency, persistence, write gate or environment isolation remains a blocker to real ordering.

### 5. Make the smallest safe change

When asked to implement, use an isolated branch and focused patch. Preserve approved LocalEats layout/branding/navigation unless the task explicitly authorises a UX change. Do not broaden APIs, weaken auth/RLS, change pricing semantics or introduce a second source of truth to make a test pass. Hand substantial engineering/release mechanics to Engineering Delivery and follow its instructions.

### 6. Verify in layers

1. Inspect and run the exact relevant Customer unit/regression tests.
2. Run the current Customer TypeScript/lint and build commands from `package.json` as applicable.
3. When API or Merchant behaviour changes, run that repository's own scoped tests/build and relevant API route, pricing, auth, persistence, migration or command tests. A Customer UI test does not prove any of those.
4. Use disposable local/emulator services or a proven isolated database for writes. Prove isolation before running them.
5. Use Preview only for the exact SHA and only after verifying every connected backend target. Use Production read-only probes only when necessary and explicitly bounded. Never test rejection by sending an authenticated mutation to a live Production endpoint when source/isolated tests can prove the guard.
6. Check CI status against the exact final commit. A green run from an earlier SHA is not evidence for the current change.

Do not repeat broad suites without a reason. If a test is flaky or fails, preserve the first failure and diagnose it; do not retry until green and hide the failure.

### 7. Separate release readiness from a real customer pilot

**Development/QA:** no real orders, payments, merchant handovers, Production mutations or Production flag changes. Report `NOT VERIFIED` where an isolated environment is unavailable.

**Source/Preview release readiness:** may include read-only live checks. A successful build, a `READY` deployment, or an authenticated read-only quote is not approval to accept an order. All relevant gates and deployments must be rechecked immediately before release.

**Real customer pilot:** this is a live business operation, not a test. It requires a separate, explicit owner instruction naming the intended Production operation and scope, consenting merchant and customer participation, an authentic customer physically within the permitted radius, a genuinely available approved shop, correct current deployed API/Customer/Merchant revisions, reviewed schema/backup/restore and rollback readiness, the precise server-side shop/customer admission and independent write gates, a safe pay-at-shop method, customer support/cancellation handling, and a post-order reconciliation plan. Server-side test identity/allowlist configuration must be handled in the deployment environment, never inferred from an email, typed into chat, or exposed in a report. Do not perform the pilot unless those prerequisites are proven and the owner has approved that exact live operation. Never describe a real customer transaction as synthetic QA.

### 8. Report completion honestly

State: task scope; repositories/branches/SHAs inspected; files changed; commands actually run and their exit results; acceptance matrix; failures and unresolved checks; environment/data-write scope; and whether any real customer operation occurred. Separate source-tested, mocked, disposable-database, Preview-read-only, Production-read-only and real-pilot evidence. Do not say “end-to-end passed” unless Customer, API/database and Merchant boundaries were each exercised as required.

## Immediate stop conditions

Stop before edits or writes if the working tree would be overwritten; the target branch/project/database is unclear; Preview may share Production data; a required gate would need changing without explicit approval; a secret or cross-tenant leak is found; the API/DB schema or deployed SHA cannot be identified; a real order could be created by a test; or order/payment/persistence outcome is ambiguous. Perform safe read-only investigation, describe the blocker and ask only for the specific missing authorisation or access when necessary.

## Repository pointers — verify before use

Customer repository: `mehey9184-maker/LocalEats-app`. Current code has included `src/services/customerPickup.ts`, `src/services/pickupMapping.ts`, `src/pickup/client.ts`, checkout components and `tests/original-pickup.test.mjs`.

Merchant Dashboard and API repository: `mehey9184-maker/LocalEats-Dashboard.2`. API code is nested under `localeats-api/`; current implementations have included `localeats-api/src/orders/pickupService.ts`, `localeats-api/src/routes/orders.ts`, write-gate/controlled-pickup middleware, and pickup/legacy-guard tests. Merchant-side skills and tests govern merchant-specific work.

These are navigation hints, not guaranteed paths. Verify the checked-out tree and exact package scripts before use.

## Invocation

Use `$localeats-pickup-launch` for a Customer pickup-specific audit, bug fix, regression review or readiness assessment. Use the smallest workflow that fits the task. For delivery/rider work or unrelated product changes, route to the correct separate skill rather than expanding this skill's scope.
