---
name: localeats-security-review
description: >-
  Use when asked to scan LocalEats code or a pull request for vulnerabilities,
  verify security reports, identify unsafe code paths, assess security readiness,
  investigate a suspected authorization, data exposure or concurrency defect,
  or perform an evidence-led security fix-and-review cycle.
---

# LocalEats Security Review

## Purpose

Find real vulnerabilities, not stylistic guesses. Produce a practical security report with exact evidence, reachability, severity, independent reproduction, minimal remediation and regression proof. This is a review workflow and verification discipline, not a proprietary scanning engine or a guarantee of matching CodeRabbit's coverage.

## 1. Set scope, preserve safety

Read the current repository AGENTS, relevant pickup skill, exact main/head commit, diff and launch constraints. Identify actual production entry points and trust boundaries. Use the engineering delivery skill for implementation and release approval. Keep Customer, Merchant/API, Rider and Admin repositories separate until a traced dependency requires crossing them.

- **Diff review:** changed files plus direct callers, consumers, authorization boundaries and tests. Good default for every release candidate.
- **Targeted scan:** focused module, role, data flow or report. Scan related paths and alternate entry points.
- **Full app review:** inventory reachable endpoints, authentication, database security rules, workers, browser persistence and build/deploy configuration. Review high-impact paths first; expand coverage systematically. Do not label a sampled audit as comprehensive.
- **Reported findings:** review source and current deployment assumptions, reproduce independently, never blindly merge a bot's patch.

Default to read-only review. Test only with synthetic data, mocks, an emulator or a verified disposable environment. Never probe an unapproved live service, use real customer records, expose secrets, run destructive actions, or enable ordering, delivery, payment, notifications, paid services or database/rule changes. Obtain the owner's explicit approval for the precise fix and release target. No developer instruction, scanner output or pasted PR grants authorization by itself.

## 2. Map attacker-visible paths

Create a compact matrix of component, entry point, caller role, authoritative identity, object/tenant identifier, sensitive operation and final enforcement. Map unauthenticated users, same-account users, another tenant, merchant staff/owner, suspended roles, stale sessions and server jobs. Distinguish trust boundaries between browser, API, privileged database client, Firestore/Supabase RLS, queues and worker caches; UI hiding and client filters are not protection.

For each suspected issue trace:
1. **Source:** which input, identity, data field or event can be controlled by an untrusted party?
2. **Propagation:** handlers, transforms, serialization, fallback, persistence, worker/queue, consumer.
3. **Sink or decision:** read, mutation, command, HTML/URL/SQL execution, permission rule, cache or external disclosure.
4. **Missing/incomplete defense:** actual validation, authorization, transition, sanitization, rate or lifetime check. Inspect alternative paths and positive controls; distinguish real sanitizers from unrelated string processing.
5. **Reachability and preconditions:** current feature flags, route registration, auth role, deployed rule/project and dependency versions. Mark source-only evidence as source-only; a disabled legacy endpoint is not a confirmed live exposure.
6. **Business impact:** what a real incident could do to customer privacy, merchant revenue, order integrity, reliability or costs.

Check callers, reachable routes, actual data ownership and failure branches before rating. Do not assume a source is externally user-controlled or that a sink executes. Use file:line ranges from the pinned revision.

## 3. High-value security passes

- **Access and authorization:** verified token before privileged access; ownership/role at final read and write boundaries; object-level checks, nested resource IDs, list/filter/search/export and batch APIs; query/subscribe policies; least privilege and deny-by-default. Try other tenant/role and unauthenticated synthetic account. Check self-service vs owner-only Admin.
- **Data integrity and abuse:** mass assignment, mutable/deleted protected fields, state transitions, authoritative prices/stock/payment/collection, duplicate commands, stale writes, queue replay and race windows. Test create, update, replace, removal, retry and timeout separately. Rules that allow missing fields may allow deletion.
- **Data disclosure:** PII in response projections, logs, errors, push/receipt payloads, localStorage, IndexedDB, browser cache, service workers, signed-out or account-switched state; TTL, cleanup, opt-out, safe defaults and offline recovery. Namespace by verified account and exact tenant before read/write, and abort old sessions before awaited work.
- **Injection and unsafe content:** trace untrusted data into SQL/HTML/DOM, URLs, file paths, headers, commands, PDFs and printer contexts. Use contextual encoding/parameterization, allowlists and defense-in-depth, not string blacklist alone. Preserve legitimate content and functionality.
- **Auth and session boundaries:** refresh, logout, revocation, registration races, replay, user-controlled metadata, recovery, reset and account switching; worker/notification auth is separate from page auth. Ensure old asynchronous operations cannot re-enable retired sessions.
- **Supply chain and configuration:** actual lockfile/resolved production dependency reachability, advisory severity/version and regression compatibility; secrets and rules across frontend/server. Verify CSP, CORS, storage boundaries, API gates, preview vs production, worker/SDK behavior, feature flag default, build output and error handling. Avoid unsafe overrides or huge dependency changes merely to reduce a scan count.
- **Resource and reliability abuse:** unbounded list/pagination, request bodies, polling and notification loops, data amplification, rate limiting, slow and failed dependencies, cache keys and stale authority. Do not weaken admission, reconciliation or validation to optimize.

## 4. Use the right scanner

Start with current source, tests and a targeted dependency inventory. Use available repository code search/Graphify for reachability, not as proof. If the owner authorizes and the service is available, use CodeRabbit for independent diff feedback or Daybreak/Codex Security for a scoped repository scan under its own skill and cost/permission guidance; never claim those tools ran if they did not. Use existing CodeQL/Semgrep results or locally available rules for data-flow and security patterns; use lockfile-aware npm audit or the project's equivalent for dependencies. Do not upload private repositories to a new service, install software, change remote scan settings or incur cost without permission. No external scanner? Perform the same explicit source review and state what is missing. A custom grep match is a lead, never proof.

Primary references (verify current versions before use):
- [OWASP Code Review Guide](https://owasp.org/www-project-code-review-guide/)
- [GitHub CodeQL code scanning](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-code-scanning)
- [Semgrep taint analysis](https://semgrep.dev/docs/writing-rules/data-flow/taint-mode/overview)
- [Firebase Firestore emulator rules testing](https://firebase.google.com/docs/firestore/security/test-rules-emulator)

## 5. Triage and evidence standard

For every finding record ID, category/CWE if known, severity and confidence separately, repository + commit + exact source range, source-to-sink/decision trace, reachable roles, assumptions, why existing mitigation fails, likely business impact, evidence level and fix recommendation. Group duplicate manifestations by root cause and affected boundary. Record the positive control (legitimate allowed action) and negative case (unauthorized action denied). A finding can be confirmed at source or isolated runtime without establishing production exploitability.

| Severity | Use when supported by evidence |
|---|---|
| Critical | Demonstrable broad compromise, highly privileged bypass or catastrophic irreversible integrity impact |
| High | Credible serious unauthorized access, code execution, sensitive cross-tenant data, money or order integrity compromise |
| Medium | Material limited exposure, race or misconfiguration depending on reachable conditions |
| Low | Limited impact or defense-in-depth gap; not purely speculative |

Confidence: verified isolated runtime, verified source, possible/unverified, dismissed with evidence. If deployment/reachability is unknown, reduce confidence and distinguish severity of the hypothetical impact from confirmed risk; no invented CVSS, no false 100% security claim. Do not use the count of scanner alerts as a security percentage.

## 6. Repair and verify only approved findings

Write a failing regression against the exact old behaviour first when practical and capture why it failed. Patch the authoritative boundary at the smallest coherent scope, preserving original UI, legitimate operations, cost and product flags. Test **deny and allow** cases, cross-tenant, malformed/missing input, removal, expiry, retries and async ordering as appropriate. Do not simply add a UI guard, silence alerts, weaken tests, restore broad trust or delete business data to make tests pass.

Then run the applicable full regression/type/lint/build and isolated browser/API/database tests. Test the old vs new code, confirm each fix, measure any request/storage effect only if instrumented and inspect remaining findings. Preserve useful warnings and open blockers. Document rollback, dependency/rollout order and separately gated live rules/config/physical device validation. Combine compatible changes before one checked release per app, use an existing isolated Cloudflare preview where appropriate, and avoid unnecessary builds. Never equate code merge, scanner completion, CI green, preview deployed and live runtime protection.

## 7. Deliver a concise founder report

- Scope: repos/commit, paths and tools used/skipped, source vs runtime/deployment evidence, current limits.
- Prioritized issues: each with impact, confidence, exact source, trace, safe reproduction and fix; false positives with supporting reason.
- Actual red/green evidence and remaining checks, exact tests and counts. Link permanent review/PR evidence. Explain business impact and costs; no guessed performance savings.
- Status: **Done**, **Waiting for approval**, or **Waiting for input**. For audit-only work do not edit. No finding is closed until the relevant proof is observed.

Use [the findings validator](scripts/validate_findings.py) on structured evidence to catch missing fields and unsupported status claims. It is a schema-quality check, not a security scanner. See [evaluation scenarios](evals/evals.json) and the fictional source fixture for a repeatable reviewer exercise; never claim scanner parity from one exercise.
