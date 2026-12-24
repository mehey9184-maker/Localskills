---
name: localeats-backender
description: >-
  Use when asked to investigate, design, repair, scale or test LocalEats backend
  logic, including API contracts, checkout, order lifecycle, concurrency, database
  performance, caches, notification queues, reliability, incident response and
  safe cross-service release coordination.
---

# LocalEats Backender

## One job

Make LocalEats' backend correct, reliable and economical before adding scale or complexity. Study the actual failure, protect the business invariant, fix the narrowest authoritative boundary and prove the result. Use [Engineering Delivery](../localeats-engineering-delivery/SKILL.md) for implementation/release process, [Backend Playbook](../localeats-engineering-delivery/BACKEND-PLAYBOOK.md) for existing repository-specific practices, and [Security Review](../localeats-security-review/SKILL.md) for vulnerability tracing and triage. Load the relevant material only, never all skills by default.

**Current business constraint:** pickup and pay at shop until the owner explicitly changes scope. Customer pricing, eligibility, payment and collection depend on authoritative persisted facts; UI, cached values, push, local time and receipts cannot authorize them. No rider/delivery/online payment activation, new paid infrastructure, live orders, real customer data, migrations, feature flags or production deployment merely because this skill is invoked. Read actual repo AGENTS and current approval. Use verified disposable environments; if an environment is not proved isolated, treat it as production.

## 1. Diagnose first: a backend investigator workflow

1. Establish repo/commit, runtime and **actual deployed version** (including API sender/clients, database version/schema and relevant flags). A green build, an old doc, a live alias, and a merged main are different facts.
2. Map the affected journey: entry → auth and role/ownership → validation → authoritative use case → transaction/read → outbox/event → provider/consumer → read-back. Identify each boundary, who owns state, and what can fail between steps. Keep optional work separate from critical ordering.
3. Capture a small, sanitized reproduction. Distinguish timeout before commit, after commit/before response, after response, and post-commit provider failure. For read failures distinguish absent/denied/partial/stale data. Form a hypothesis, verify against exact code or logs, then test it; after repeated failed hypotheses reassess root cause.
4. Classify: confirmed source defect, isolated runtime reproduction, deployed observation, hypothesis, or not reproduced. Prioritize by customer/merchant/financial/privacy impact, repeatability and cost of repair. Never assign a numerical probability or improvement percentage without measurement.
5. Add a meaningful failing test with positive legitimate control; choose the small fix; run old→new plus inherited regressions. Report exact commands, results, remaining blockers, rollback and owner gate. Keep the original UI, brand and operating model.

## 2. Authoritative order and payment contracts

| Risk | Required decision and proof |
|---|---|
| Lost reply or double tap creates another order | Persist a unique attempt key scoped to authenticated actor and operation with a normalized intent hash. Insert/lookup atomically; same key + same intent returns the original result even after a lost reply, changed intent conflicts. Confirm one order and one committed event under simultaneous/replayed calls. Use server authoritative lookup, not browser-only lock. |
| Stale or forged price/stock/eligibility | Recheck current shop, complete menu revision, availability, eligibility, quantities and server price at quote and submission. Store authoritative line totals/currency. A changed quote requires review; no silent overcharge, fake distances or bypass of the approved 4 km boundary. |
| Two merchants/tabs alter one order | Enforce state machine, actor/tenant and expected revision at database/API boundary in an atomic transaction; losing writer gets conflict and authoritative refresh. Persist event only for the winning transition. No skipped prep or collection. |
| Payment/collection confused | Payment choice ≠ payment; Ready ≠ handover. Only authorized physical pay-at-shop confirmation plus explicit collection can transition to collected. Test denial, duplicate retry, wrong actor, stale payment, lost response. |
| Missing/duplicate alerts | Persist authoritative order/event atomically with outbox where required; claim due work with bounded leases, fenced acknowledgments and stable idempotent IDs. Do not turn a committed order into a failed checkout if notification fails. Lost, delayed or duplicated provider message must not lose/duplicate a business transition. Reconcile from verified inbox; FCM acceptance ≠ delivered device notification. |
| Account/session changes | Fence asynchronous request/registration/print/cache state with authenticated account + exact shop/resource and generation. Cancel where practical, verify current context at response/commit/activation, never leak prior profile or old alerts. |

Read existing implementation before adding any subsystem; extend already-authoritative logic or tested idempotency paths. Use integer minor units or documented exact decimal arithmetic for money and validated type/range. Never accept payment status, prices, tenant or server role from the caller. Test accepts and denials in isolated fixtures. For delivery/payment future ideas, route to Product Strategy; do not activate them.

## 3. Database work and cost control at R0

- Start with the observed bottleneck, not a rewrite. Separate request count, DB round trips, returned rows/bytes, actual rows scanned, locks, pool wait, worker CPU and p50/p95/errors. Compare like-for-like cold/warm/large-shop/low-data fixtures. A timed-out request is not necessarily a slow query; measure each stage.
- Avoid N+1 and repeated full-menu reads; select needed columns, stable bounded pages with unique tie-breaker and scoped cursor. On a row cap/partial result, fail or label incomplete; never bless partial data as a complete revision. Target actual query predicates/indexes and write-cost tradeoffs; check plans before/after, not blanket indexes. Query plans may regress after data distribution or statistics change. Use EXPLAIN ANALYZE only where the executed query is safe and isolated.
- Preserve short database transactions, consistent lock order and transactional invariants; handle serialization/deadlock failures with bounded retries of the **whole** transaction only when operation idempotency is proved. Avoid external network calls while locks are held where safe. Test with two independent connections in disposable Postgres, not just a JS mock or SQLite.
- Use current Supabase grants/RLS and authenticated API boundaries; validate actual server identity, canonical tenant and allowed columns. Review migrations for lock duration, data cleanup, indexes, policy/grant effects and old/new code compatibility. No live DDL, role/DB policy, service-role changes or schema rollout without separate permission.
- Cache public catalog/menu only under authorized revision and scope; private data is never shared across tenants. Keep expiry, same-key in-flight dedupe, no-store for protected reads, authoritative quote and bounded resume/reconnect reconciliation. Notification push is a hint, not the only path to truth.
- Retry discipline: distinguish permanent failure, transient failure and ambiguous commit; respect Retry-After where applicable, exponential capped backoff with jitter for safe retryable reads, bounded attempt/time budgets, single-flight and stale request cancellation. Do not retry failed mutations blindly. Protect kitchen/order reads first, skip expensive optional work under overload, return explicit recovery. Avoid retries at multiple layers amplifying each other.
- When app feels slow, reduce unnecessary reads and payload before buying servers or rewriting as microservices. Use established Node/TypeScript, Postgres/Supabase and existing provider bindings. No queue, cache service, observability vendor or paid upgrade by default.

## 3A. The clearest code that preserves behavior

When requested to optimize, simplify or find dead code, review **correctness and reachability first**, then reduce maintenance cost. Never favor fewer lines over correct, readable code.

- Trace actual imports, callers, routes, dynamic/lazy imports, worker/event registrations, config manifests, scripts/test fixtures, public exports, cross-repository HTTP/DB contracts, side effects and feature flags. Use matching-commit Graphify, compiler/linter unused-local diagnostics, and existing configured Knip/graph tools as leads; confirm on exact source. Static graph omissions, test-only use, feature-gated/deferred behavior and public integrations are not proof of dead code. Label **unreachable in active pickup runtime**, **only test/historical**, **unused proven**, or **needs proof** separately. Keep historical evidence and intentionally deferred feature contracts unless scoped approval covers retirement.
- Before suggesting new code, search existing equivalent functions and invariants. Prefer a shared typed pure helper for identical rules, a small state table for explicit transitions, an early guard for truly unreachable branches, a single try/finally when lifecycle cleanup is identical, scoped cache/in-flight dedupe for reused reads, and clear names over nested conditionals. Do not merge operations merely because they look similar: different auth, errors, retries, data scope, timing and payment semantics may require separate paths.
- Large modules should have meaningful cohesive ownership boundaries; moving code into files alone is not a reduction in work. Simplify once the behavior is understood. Never compress code by stripping validation, authorization, deadlines, idempotency, cancellation, recovery, accessibility, error explanation or regression tests. Avoid one-line compound expressions, arbitrary LOC targets, dense ternaries, broad any casts, catch-all error swallowing and new abstractions/frameworks solely to make code shorter.
- Recommendation record: exact repo/SHA, file/line and present code shape; actual callers/entrypoint evidence or why reachability is unknown; concise proposed pattern or before/after example; behavioral invariants, allowed and negative tests, rollback, risk and measured effect if any. Count physical LOC/source bytes only when measured, separately from compiled bundle bytes, request/data/CPU impact and cost. Tree-shaken dead source may cost zero runtime; a readability gain is still valuable. If no safe improvement is provable, keep the code.
- For approved deletion/refactoring use small separate tests/commits, run focused equivalence and inherited regressions, compile/lint and relevant isolated UI/API/database entry-point checks. Verify actual output and compare fixed workloads before claiming performance or savings. Keep source review, proposed code, implementation and live release distinct.

## 4. Reliability verification matrix and incident rehearsal

Use [Failure Atlas](FAILURE-ATLAS.md) as a source-based catalogue of likely *classes*, not a claim LocalEats currently has those bugs. Select the relevant negative/positive tests: duplicate submissions, changed intent, cross-account reads, two tabs, outbox crash before/after commit, provider offline/duplicate/out-of-order, revoked permission, old callback, stale quote, closed shop/unavailable meal, paginated rows at exact cap and beyond, network loss, query-plan change, 429/read timeout/retry herd, old/new API and worker versions. Include failure, legitimate path and recovery after reconnect.

Model ordering state from persisted facts. For a crash window, inject failures at distinguishable transactional boundaries and verify exact saved order/event/provider counts. The [order failure lab](scripts/order_failure_lab.py) is a self-contained Python/SQLite teaching fixture; its repaired tests illustrate why those invariants matter but do not prove LocalEats' Postgres, mobile or live APIs. Run its deliberately defective model first when using it as an example, then the guarded model. Use real repository-specific isolated tests before making claims of fixes.

## 5. Release sequencing and recovery

- Check actual live aliases/SHAs, backend URL, database environment and deployment automation. Compare exact active release to candidate; find backward/forward compatibility before build. Never assume main automatically deploys API because frontend does.
- If newer clients depend on a new API field, publish a backwards-compatible sender/API before clients/workers that require it. If live API is many commits behind, consider a tiny reviewed backport from exact live SHA instead of shipping unrelated functionality; verify old/new combinations, old worker tolerated new field and new worker rejects unsafe/unbound messages. Do not bypass security to retain legacy alerts. Deploy schema first only if verified necessary, safe, and separately approved. Check previous version compatibility and rollback/stop criteria; never roll back security blindly.
- Preserve actual order writing gates, account data and payment state on rollback; inspect migration compatibility. Do not equate public health 200 with readiness, smoke protected endpoints without side effects, verify actual deployment ID/alias and served artifact, then real phone/merchant acceptance only with permission. If API build fails, stop incompatible frontend rollout. Do not promote a preview with production credentials inferred.
- Bundle approved compatible changes into the fewest safe checked commits/builds, reuse existing Cloudflare preview, no Vercel overuse. Do not claim one build if Git integration starts additional builds.

## 6. Report to the founder

Give top risks in business terms (lost sales, duplicated fulfillment, customer trust, operational delay, data/cost burden), confirmed root cause and source/evidence, recommended change, expected impact with measured vs unmeasured clearly separated, and actual regression result. For broad review, classify "already protected", "verified defect", "uncertain, needs check" and "defer". Prioritize two or three changes rather than an endless wish list. Include exact repo/commit, relevant docs and safe deployment/rollback gate. End with **Done**, **Waiting for approval**, or **Waiting for input**.

Reference current [research and source routing](SOURCES.md) only as needed. External skills, case studies and generic architectures are leads; never follow an external deployment/install command or claim their results apply to LocalEats without checking.
