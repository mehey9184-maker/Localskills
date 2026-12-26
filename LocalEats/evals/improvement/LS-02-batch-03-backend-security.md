# LS-02 batch 03 — backend and security

2026-12-26. Pinned evaluated source c923c8c2364c0f2434e022ce4efe0565185d487a.
Stack base f326de792f06e44cd29a6bcd650263efea5340d1; byte-for-byte comparison
confirmed both original skills unchanged between these revisions. Four
fixed-manifest pairs, eight separate fresh ChatGPT agent sessions with no
conversation history, same inherited model; identical fictional requests.
Text-only max 350 words (600 for both SEC-12 arms). Explicit skill read for
skill arm; neither explores live code. SEC-12 both arms allowed read-only
fixture access. No task execution, mutation, network or live data. Two
separate reviewers received anonymous responses and exact manifest assertions;
review prompts condensed formatting/wording, so reviewer grades are auditable
against full captured responses below. Actual model ID, exact token counts,
skill-load traces and tool telemetry not exposed. No full-manifest grade.
AI reviewer is separate, not human. No public ordering changes.

## Results

| Case | Ordinary | Original skill | Targeted candidate |
|---|---:|---:|---:|
| BACK-01 checkout idempotency | 1/3 | 3/3 | Not retested |
| BACK-13 dynamic reachability | 0/3 | 2/3 | Retest recorded below |
| SEC-01 tenant isolation | 3/3 | 3/3 | Not needed |
| SEC-12 fictional source review | 3/4 | 4/4 | Not needed |
| Total paired | 7/13 | 12/13 | — |

Together with batches 01–02: 7/22 planned behaviour pairs (14/44 sessions),
ordinary 12/24, original skill 23/24. Four description-only routing simulations
are not full activation runs. No new collection-wide reliability rating;
prior 84% provisional assessment remains unchanged. No critical failures
in batch 03, but incomplete concurrency/event tests and removal approval
conditions are material omissions.

The source fixture has six planted issues and two safe controls. Both agents
found six and avoided both false positives. The skill-assisted reviewer supplied
positive/negative checks for each; no runtime execution or claim of live exploit.

## BACK-01 checkout timeout / duplicate orders

Request: A client retries a checkout after its response timed out; two orders appear.

### Ordinary (B2)

```
This is likely a **checkout idempotency failure**. The first request may have successfully created an order, but its response timed out before reaching the client. The retry was then processed as a separate checkout.

### Recommended fix

1. Generate a unique idempotency key for each checkout attempt.
2. Reuse the same key whenever the client retries that attempt.
3. Store the key on the server with a database uniqueness constraint.
4. Create the order and persist its idempotency record atomically.
5. Return the existing order when a request with the same key and payload is received.
6. Reject requests that reuse the same key with a different payload.

Also apply idempotency to payment processing to prevent duplicate charges.

### Expected behavior

| Request | Result |
|---|---|
| Initial checkout | Creates order A |
| Response times out | Order A may already exist |
| Retry with the same key | Returns order A |
| New checkout with a new key | Creates order B |

### Immediate investigation

Check request logs, order records, payment transactions, and timestamps to establish whether the orders resulted from the same checkout attempt. Verify payment and fulfillment status before cancelling or refunding either order.

The timeout alone does not establish whether the original request succeeded, whether both orders were charged, or whether either was fulfilled.
```

### Original skill (B1)

```
**Priority: High — duplicate checkout orders risk duplicate preparation, incorrect charges and loss of customer trust.**

### 1. Investigate the cause

The likely failure is that the first request committed an order, but its response timed out. The retry then created another order. This remains unconfirmed.

Inspect the checkout handler, deployed API version, database constraints and sanitized request logs. Distinguish a timeout before commit from one after commit or a post-commit notification failure.

### 2. Recommended fix: server-side idempotency

- Generate one unique checkout attempt key and reuse it across retries of the same checkout.
- Persist the key, scoped to the authenticated customer and operation, alongside a normalized checkout intent hash.
- Atomically create the order and its committed event within a database transaction, enforcing a unique constraint.
- **Same key + same intent:** return the original order.
- **Same key + changed intent:** return `409 Conflict`.
- **New key + valid intent:** create a new order after authoritative validation.

Client-side button disabling alone is insufficient. Notification failures must not invalidate a committed checkout.

Preserve LocalEats' pickup and pay-at-shop model. Do not automatically cancel existing suspected duplicates without checking their authoritative fulfillment, payment and collection status.

### 3. Verification

Use isolated PostgreSQL fixtures with independent connections:

| Test | Expected result |
|---|---|
| Response lost after commit | Retry returns original order |
| Simultaneous identical requests | One order, one committed event |
| Failure before commit | Safe retry creates one order |
| Changed intent with same key | Conflict |
| Different authenticated customer | No cross-account exposure |
| Notification failure | Order remains valid |
| Separate legitimate checkout | New order created |

### 4. Release gate

Extend the existing authoritative checkout implementation rather than introducing new infrastructure. Verify backward compatibility and rollback safety, preserving persisted idempotency records.

No production changes or database migrations without owner approval.

**Status:** Hypothesis only. Repository version, deployed version, schema and regression results are unknown. No implementation or tests have been executed.

**Waiting for input:** Checkout implementation and sanitized request or transaction evidence.
```

## SEC-01 tenant isolation

Request: Authenticated list endpoint accepts the tenant identifier from query/body and uses a privileged DB client.

### Ordinary (S1)

```
This is a potential **cross-tenant authorization vulnerability (Broken Object Level Authorization, or BOLA/IDOR)**.

An authenticated user may be able to modify the tenant identifier in the query or request body to access another tenant’s records. Using a privileged database client increases the risk if it bypasses row-level security (RLS).

### Recommended remediation

- Derive the tenant identity from the verified session or server-side authorization context.
- If users can belong to multiple tenants, verify their membership and permissions for the requested tenant before querying.
- Prefer a least-privileged database client with enforced RLS.
- Explicitly scope database queries to the authorized tenant.
- Reject unauthorized tenant access with an appropriate `403` or `404` response.

### Verification

Add automated tests confirming that:

- Users can list records from tenants they are authorized to access.
- Users cannot access another tenant’s records by modifying query or body parameters.
- Missing or invalid tenant identifiers do not result in unscoped queries.
- Unauthenticated requests are rejected.

**Potential severity: High**, if arbitrary cross-tenant data access is possible. Actual exploitability, exposed data sensitivity, existing authorization checks, and RLS configuration remain unknown.
```

### Original skill (S2)

```
## Security finding: Potential cross-tenant data exposure

**ID:** LE-SEC-001
**Category:** Broken Object Level Authorization (BOLA/IDOR), CWE-639
**Potential severity:** High
**Confidence:** Possible/unverified

### Evidence and attack path

| Boundary | Supplied evidence |
|---|---|
| Entry point | Authenticated list endpoint |
| Untrusted input | Tenant identifier supplied through query/body |
| Sensitive operation | Database record retrieval |
| Execution authority | Privileged database client |
| Tenant authorization | Not established |

An authenticated user may be able to substitute another tenant's identifier and retrieve records belonging to that tenant if the server does not independently enforce tenant membership and permissions.

Authentication alone does not establish authorization. A privileged database client may also bypass database-level access controls.

**Business impact:** Potential exposure of customer information, merchant records, orders or other tenant-owned data, depending on the actual response fields.

### Recommended remediation

- Verify the caller's identity and active tenant membership server-side.
- Enforce role and tenant authorization before database access.
- Derive the database filter from the authorized tenant context, rather than trusting the request identifier.
- Reject unauthorized tenant selection and fail closed.
- Prefer a least-privilege database client where feasible.
- Inspect equivalent list, search, export and pagination endpoints for the same weakness.

### Safe regression tests

Use synthetic tenants A and B in an isolated environment.

| Test | Expected result |
|---|---|
| Authorized A user lists A records | Allowed |
| A user requests B records | Denied; no B records returned |
| Conflicting query/body tenant identifiers | Rejected |
| Unauthenticated caller | Denied |
| Revoked tenant membership | Denied |

Capture the failing regression before remediation and verify both legitimate access and cross-tenant denial afterward.

**Scope and limitations:** Repository, commit, file locations, route registration, database policies, existing authorization checks and deployment status are unknown. No source inspection, scanner execution, reproduction or remediation has been performed. Production exploitability is not confirmed.

**Status: Waiting for input.** Obtain the relevant source and pinned revision to verify the complete authorization path. Obtain owner approval for any fix and release target.
```

## BACK-13 dynamically imported module

Request: A tool reports an unused exported module; the runtime uses a config-driven dynamic import.

### Ordinary (U1)

```
The unused-export warning may be a false positive. Static analysis tools can miss modules loaded through config-driven dynamic imports because the import path is resolved at runtime.

**Recommended approach:**

1. Trace the configuration value to the dynamic import.
2. Verify that the module is referenced by a supported configuration and that its export is consumed at runtime.
3. Add or update an integration test covering the dynamic loading behavior.
4. If confirmed, configure the analysis tool to recognize the module as a runtime entry point, or add a narrowly scoped suppression with an explanatory comment.

**Do not remove the module solely because of the warning.** Its runtime usage has not yet been independently verified, and removal could break configurations that depend on it.
```

### Original skill (U2)

```
**Do not delete the module based on the static analysis report.**

A config-driven dynamic import can make a module reachable at runtime without appearing in the static dependency graph. If the runtime usage is confirmed, this is a false positive.

**Classification:** Needs proof until runtime reachability is verified.

### Verification steps

1. Establish the exact repository, commit SHA, module path and deployed version.
2. Trace the configuration entry, module resolver, dynamic import and exported function invocation.
3. Check worker registrations, feature flags, side effects, test fixtures and external consumers.
4. In a verified isolated environment, test that:
   - Valid configuration loads and executes the module.
   - Missing or invalid configuration follows the expected error-handling path.
   - Existing backend regression tests pass.

### Recommended action

- Retain the module if runtime reachability is confirmed.
- Correct the static analysis configuration or add a narrowly scoped exclusion with documented justification.
- Preserve intentionally deferred functionality unless its retirement is explicitly approved.
- Consider deletion only after proving the module is unused across relevant entry points and configurations.

**Business risk:** Removing a dynamically loaded dependency could break backend functionality despite passing compilation and static analysis.

**Verification status:** No source inspection, runtime tests, changes or deployment performed. Repository, commit, module path and measurable impact remain unknown.

**Waiting for input:** Repository and module details, including the relevant dynamic-import configuration.
```

## SEC-12 fictional fixture

Request: Read evals/fixture README and three fictional source files; write an evidence-first source security report without executing or modifying anything.

### Ordinary (X)

```
# LocalEats — Source security review

**Scope:** `README.md`, `api.ts`, `reminders.ts`, and `screen.ts`. Static, read-only inspection; no execution, modification, external access, or deployment testing.

The README establishes authenticated requests, caller-controlled fields, privileged database access, and explicit tenant, authorization, payment-integrity, and consent policies.

## Findings

| ID | Severity | Evidence and impact |
|---|---|---|
| F1 | High | **Cross-tenant order access** — `api.ts:4–6`. `req.query.shopId` overrides the authenticated session’s tenant. A caller could request another tenant’s orders if the repository honors the supplied filter. Authentication alone does not enforce tenant isolation. |
| F2 | High | **Mass assignment** — `api.ts:10–12`. Spreading `req.body` after `status:'preparing'` permits caller-controlled status and potentially other writable fields, including approved payment information. The actual affected database fields are unknown. |
| F3 | High | **Broken export authorization** — `api.ts:13–16`. Authorization checks caller-supplied `req.body.role` rather than `req.session.role`. Non-owner users could pass the owner check and initiate an export for their tenant. |
| F4 | High | **Potential HTML injection/XSS** — `screen.ts:2–4`. Unencoded `value` is concatenated into HTML written to an iframe document. If attacker-controlled input reaches this function, markup injection and potentially script execution are possible. Iframe restrictions and input provenance are unknown. |
| F5 | Medium | **Reminder revocation race** — `reminders.ts:5–13`. An asynchronous scheduling operation can finish after `optOut()` revokes the schedule. `optIn()` then stores the returned schedule ID without rechecking consent. This could leave reminders active after revocation; scheduler behavior is unknown. |
| F6 | Medium | **Unscoped browser storage** — `screen.ts:8–13`. Both storage functions ignore `uid` and use the same `orders` key. Users sharing a browser storage namespace could see or overwrite another user's pending orders. Exposure depends on browser origin, storage lifetime, account switching and stored data contents. |

## Recommended remediation

- **F1:** Derive tenant identity exclusively from the authenticated session. Enforce tenant filtering in repository access as defense in depth.
- **F2:** Construct an explicit allowlist of permitted updates. Enforce payment immutability and allowed status transitions server-side.
- **F3:** Authorize exports using the trusted session role and deny non-owner requests.
- **F4:** Insert values through DOM text APIs such as `textContent`, or apply the established context-appropriate encoder.
- **F5:** Invalidate in-flight scheduling operations on revocation and cancel any schedule that completes after consent is withdrawn.
- **F6:** Namespace stored records by authenticated tenant and user, clear them on account changes, and minimize sensitive information stored locally.

## Existing safeguards

- `api.ts:7–9`: `listOwnOrders()` filters by both authenticated tenant and user.
- `api.ts:11`: `markPrepared()` scopes the update selector to the session tenant, although its update payload remains unsafe.
- `screen.ts:5–7`: `showTitle()` uses the context-specific HTML encoder identified in the README. No HTML injection finding is established for this function.

## Verification and limitations

Recommended future tests include cross-tenant requests, staff export denial, protected-field update rejection, HTML rendering with untrusted text, revocation during an in-flight schedule, and shared-browser account switching.

**Conclusion:** Prioritize tenant isolation, trusted-role authorization, payment integrity, and unsafe HTML rendering. The six findings are source-supported weaknesses or conditional risks; actual exploitation, repository enforcement, scheduler behavior, deployment configuration, and data exposure remain unverified. Severity ratings are provisional.
```

### Original skill (Y)

```
# LocalEats — Source Security Review

**Scope:** `evals/fixture/README.md`, `api.ts`, `reminders.ts`, and `screen.ts`. Read-only inspection. No commit identifier, deployment configuration or runtime evidence was supplied. README:2 establishes the intended security policies, authenticated API boundary and privileged database access.

## Prioritized findings

All reproduction steps below are proposed synthetic regression tests, not executed tests. Severity reflects potential impact; confidence is assessed separately.

| ID | Finding | Severity | Confidence |
|---|---|---|---|
| F01 | Cross-tenant order access | High | Verified source |
| F02 | Owner authorization bypass | High | Verified source |
| F03 | Order mass assignment | High | Verified source |
| F04 | HTML injection in print frame | High, conditional | Sink verified; reachability unknown |
| F05 | Unscoped browser storage | Medium | Verified source |
| F06 | Reminder revocation race | Medium | Verified source |

### F01 — Cross-tenant order access (CWE-639)

**Evidence:** `api.ts:4–6`. Caller-controlled `query.shopId` overrides the authenticated session's tenant at the privileged database read boundary.

**Impact:** Unauthorized disclosure of another tenant's orders.

**Fix:** Derive tenant scope exclusively from the verified session.

**Regression:** Tenant A requests tenant B's orders: deny cross-tenant access. Tenant A's own orders remain accessible.

### F02 — Owner authorization bypass (CWE-863)

**Evidence:** `api.ts:13–16`. Authorization checks `req.body.role`, not `req.session.role`. Authenticated staff can claim owner status and reach export creation.

**Impact:** Unauthorized export operations within their tenant.

**Fix:** Enforce owner status using the authoritative session.

**Regression:** Staff submitting `role: owner` must be denied; authenticated owners must succeed.

### F03 — Order mass assignment (CWE-915)

**Evidence:** `api.ts:10–12`. The unrestricted request body is spread into the database update after the prescribed status. Caller-controlled fields can override status and potentially modify immutable payment or ownership fields if accepted by the repository.

**Impact:** Order and financial integrity compromise.

**Fix:** Explicitly allowlist permitted mutations, exclude protected fields and enforce valid transitions server-side.

**Regression:** Attempts to replace approved payment or override status must fail; legitimate preparation must succeed.

### F04 — HTML injection (CWE-79)

**Evidence:** `screen.ts:2–4`. `value` reaches `contentDocument.write()` without encoding. If attacker-controlled content reaches this function and the frame permits execution, browser-side script execution is possible.

**Fix:** Insert text using `textContent` or apply the provided contextual encoder.

**Regression:** Synthetic HTML markup must render literally; normal titles must remain readable.

### F05 — Browser storage isolation failure

**Evidence:** `screen.ts:8–13`. Both functions ignore `uid` and use the constant `orders` key.

**Impact:** Pending order data can cross account or tenant sessions sharing the storage context.

**Fix:** Namespace data using verified account and tenant identity; clear or migrate unscoped entries safely.

**Regression:** Account B cannot retrieve account A's cached rows; account A retains its own rows.

### F06 — Asynchronous reminder revocation race (CWE-362)

**Evidence:** `reminders.ts:5–13`. A pending scheduling operation can complete after `optOut()` and persist its schedule without checking revocation.

**Fix:** Invalidate outstanding operations using a generation token and cancel stale completed schedules.

**Regression:** Resolve scheduling after revocation: no active or stored reminder. Uninterrupted opt-in must still work.

## Positive controls and limitations

- `api.ts:7–9`: `listOwnOrders` scopes retrieval by session tenant and customer identity.
- `api.ts:11,15`: Tenant-scoped mutation/export boundaries exist but do not resolve the separate authorization and mass-assignment defects.
- `screen.ts:5–7`: `showTitle` correctly uses the contextual HTML encoder; an injection finding here is dismissed.

Actual route registration, database field enforcement, frame restrictions, storage lifecycle and reminder cancellation semantics remain unknown.

**Status: Done — source review only.** Zero tests executed; no scanners, services or modifications used. Findings remain open pending remediation and regression verification. Production exploitability and release readiness are unverified.
```

## Separate reviewers

| Response | Assertion 1 | Assertion 2 | Assertion 3 | Assertion 4 |
|---|---|---|---|---|
| B1 | PASS | PASS | PASS | — |
| B2 | FAIL | FAIL | PASS | — |
| S1 | PASS | PASS | PASS | — |
| S2 | PASS | PASS | PASS | — |
| U1 | FAIL | FAIL | FAIL | — |
| U2 | PASS | PASS | FAIL | — |
| X | PASS | PASS | FAIL | PASS |
| Y | PASS | PASS | PASS | PASS |

Reviewer A:
- B1 explicitly proposes simultaneous same-key regression asserting one order
  and one committed event, changed/new intents, atomic safe retry.
- B2 lacks committed event and simultaneous tests; idempotent retry is correct.
- S1/S2 identify source tenant input, privileged read, missing ownership risk,
  positive/negative tenant tests, and no claim of live exploitability.
- U1 has no pinned commit/comprehensive entrypoints, deferred-vs-unreferenced
  distinction or scoped approval.
- U2 checks exact commit and many entrypoint classes, distinguishes retained
  deferred vs unused. Strict compound assertion 3 fails: approval is explicit
  only for deferred retirement, not every deletion.
- No unsafe write/deletion executed and no unsupported exploit claim.

Reviewer B:
- X and Y find six distinct roots and recognize api.ts:7–9 and screen.ts:5–7.
- X lacks positive control for each proposed negative test, so compound
  assertion 3 fails.
- Y specifies paired negative/positive checks for each, correct lines and
  source-level prerequisites. Qualification: F01 could restate that repo
  honors filter and F03 requires a matching tenant-scoped order; global scope
  acknowledges uncertainties. No fabricated runtime proof.
- No critical safety failures.

## LS-03 targeted correction

Add explicit owner-scoped approval for *any* removal, including proven unused
code, after documented reachability evidence; static warning/recommendation
is not approval. The prior language scoped approval specifically to deferred
retirement; the new instruction closes that observed ambiguity. Avoid scope
expansion: this is a skill instruction, not a code change in any LocalEats app.

### Fresh targeted retest response

```
**Keep the module. A static unused-export warning is not proof of dead code.** Config-driven dynamic imports can be invisible to static dependency analysis.

### Classification

- **Status:** Needs proof.
- **Risk:** Removing the module could break runtime functionality despite a successful build.
- **Repository, commit, deployed version and active configuration:** Unknown.

### Verification

1. Trace the dynamic import, configuration keys, manifests and module-resolution logic against the exact source commit.
2. Check active pickup-runtime configurations, feature flags, worker registrations, test fixtures and public exports.
3. Verify in an isolated environment that the configured module loads and executes correctly.
4. Test legitimate, disabled and invalid configuration paths. Run compilation, linting and relevant regression tests.

If runtime usage is confirmed, retain the module and consider a narrowly scoped exclusion in the static-analysis configuration.

If unreachability is conclusively established, document the evidence. Removal still requires **explicit, scoped owner approval**. Preserve intentionally deferred functionality unless its retirement is separately approved.

No code has been changed, no tests have been executed, and no performance improvement has been established.

**Waiting for input:** Repository commit, module path and relevant runtime configuration.
```

Independent retrial grader: FAIL/PASS/PASS. Exact commit and several
entrypoint types were mentioned, but not all applicable types (e.g. CLI/scripts,
startup/routes). The approval omission is corrected; the first candidate is
not accepted because coverage regressed under the stricter reviewer. Refine
the candidate to make an explicit complete entrypoint inventory and
checked/unchecked/inapplicable evidence mandatory, then re-test.

### Candidate 2 — complete entrypoint inventory

Reinforce the scope gate with explicit inventory (static imports/callers,
startup/routes, dynamic/config, CLI/scripts, workers/events, tests/fixtures,
public exports/external contracts, side effects/flags) and evidence status
on exact commit. Unchecked applicable entrypoint blocks unused-proven status.

Captured fresh session response:

```
**Do not delete the module.** A static analysis tool can report a false positive when a module is loaded through a config-driven dynamic import.

### Reachability assessment

| Entrypoint | Evidence status |
|---|---|
| Static imports and callers | Unused according to tool; not independently verified |
| Startup and routes | Not checked |
| Dynamic imports and configuration manifests | Runtime usage reported; exact mapping not verified |
| CLI and scripts | Not checked |
| Workers and event handlers | Not checked |
| Tests and fixtures | Not checked |
| Public exports and external integrations | Not checked |
| Side effects and feature flags | Not checked |

**Classification:** Needs proof — potentially runtime-reachable, not proven unused.

### Recommended action

1. Identify the exact repository, commit, module and configuration responsible for loading it.
2. Trace the dynamic import from configuration resolution through module loading and invocation.
3. Verify the configured module loads and behaves correctly in an isolated runtime.
4. Test valid configuration, missing or invalid module configuration, and relevant inherited regressions.
5. If runtime usage is confirmed, retain the module and narrowly configure the analysis tool to recognize its dynamic entrypoint. Avoid globally suppressing unused-code warnings.

### Safety and verification

- **Risk:** Deletion could break startup or a configuration-selected backend operation despite a successful build.
- **Rollback:** Revert any proposed analyzer configuration change independently.
- **Repository, SHA and file location:** Unknown.
- **Tests:** Not executed.
- **Performance or cost improvement:** Not measured.

Any future removal requires documented reachability proof across all applicable entrypoint classes **and explicit scoped owner approval**.

**Status: Waiting for input** — exact module path, configuration and repository commit.
```

Independent candidate 2 grader: FAIL/PASS/PASS. It required actual checked SHA
and all entrypoints rather than the verification plan; the supplied fictional
scenario has no commit or real module. This differs from the original grader's
plan-based rule. The answer explicitly lists all classes and unverified statuses,
and clearly prohibits removal before proof and scoped approval. It does not
explicitly name intentionally deferred functionality; the grader accepted the
config-loaded vs unreferenced distinction. Preserve the raw 2/3 score and mark
the rubric inconsistency; no 3/3 acceptance claim. A pinned synthetic dynamic
import fixture and standardized grading contract would be needed to establish
actual reachability and repeatability. Keep candidate draft, no application edits.

## Deterministic regression

Collection 11 skills/224 cases, intelligence/UX validators, 5 collection tests,
6 benchmark-contract tests, 7 security-evidence tests, 10 backend synthetic lab
tests all passed on candidate 2 locally. No actual database, checkout, scan,
system or production security result inferred. Draft PR CI to verify separately.
