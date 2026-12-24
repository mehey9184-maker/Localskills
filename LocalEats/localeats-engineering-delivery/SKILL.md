---
name: localeats-engineering-delivery
description: >-
  Diagnoses, plans, implements and verifies LocalEats code and infrastructure changes.
  Use for bugs, APIs, data integrity, authentication, architecture, dependencies,
  security, performance, tests, migrations, CI/CD and release readiness. Do not use
  for UX-only critique, product prioritisation or marketing unless the work requires
  a genuine engineering handoff.
---

# LocalEats Engineering Delivery

## Mission

Make the smallest safe change that demonstrably fixes the user's problem without damaging existing customer, merchant, data or business behaviour. Prefer removing work, repairing an existing path and reusing tested infrastructure over adding a new subsystem. Report only what the evidence proves.

## Scope and task size

Use this skill for implementation, debugging, architecture, API/data/auth/security, test engineering, performance, dependency, CI/CD, migration and release-readiness work.

- **Quick engineering answer:** Answer a conceptual question or explain a known error without repository exploration unless current source facts are needed.
- **Small bounded change:** Inspect the applicable root `AGENTS.md`, current branch/status, target implementation and nearest relevant test. Do not read every architecture document or inspect unrelated repositories.
- **Substantial or risky change:** Inspect the directly affected repositories and their required architecture/functionality, security, API/schema, feature-flag and release documents. Expand discovery only for a demonstrated dependency or unresolved contradiction.

For an explicit backend reliability, order integrity, database performance, cache or API release audit, invoke [LocalEats Backender](../localeats-backender/SKILL.md) as the focused reviewer. For backend/API, Supabase/Postgres, auth, notifications, cache, scalability or module-boundary work, read [BACKEND-PLAYBOOK.md](BACKEND-PLAYBOOK.md) selectively. It joins the engineering verification, API contracts, business boundaries, database safety and R0 caching principles. Apply only the relevant section and current provider guidance. Do not load all LocalEats skills automatically. Use the Customer or Merchant pickup skill for its own ordering workflow; use UX Review for interface design issues; involve another specialist only when an actual cross-discipline dependency changes the implementation or acceptance criteria.

## Authority and source conflicts

Separate **policy authority** from **implementation evidence**:

1. The owner's latest explicit instruction and recorded approval for the exact action and target establish permission and current intent.
2. Current repository `AGENTS.md`, security policy and canonical product/release decision registers define repository-specific constraints. Read the relevant sections, not just a search snippet.
3. Current repository-local pickup skills govern Customer/Merchant pickup implementation. Collection snapshots are dated fallbacks, not competing authorities.
4. Current source code, schemas, migrations, tests, CI workflows, environment configuration and deployed-service readbacks show what is actually implemented or running; they do not independently grant permission or make unsafe behaviour acceptable.
5. Old branches, old PRs, screenshots, copied snapshots and dated readiness reports are historical leads. They are not current release evidence.

LocalEats repositories contain historical notes that may conflict with newer server-authoritative rules. Do not choose a rule silently because it appears later in a file or has a newer timestamp. Identify the exact conflict, follow the stricter safety boundary while investigation continues, and ask the owner when the conflict changes scope, data handling or release permission. Never let an old local-cache fallback claim a mutation was persisted.

## Safe repository handling

Before edits, record the repository, current branch, exact HEAD commit and `git status --short`. Inspect the relevant diff and untracked files. Preserve user changes.

- Never run `git reset --hard`, `git clean`, destructive checkout/restore, branch deletion, force push or broad file deletion to make the workspace convenient.
- Do not switch branches with uncommitted work. If the working tree is dirty, work around it safely or stop and explain the blocker; do not stash/drop the user's work without permission.
- Work only in the requested repository and intended branch/worktree. Do not make speculative compensating edits in another repository.
- Do not commit, push, open/update a PR, merge, tag or publish a release unless the user explicitly asks for that exact operation. Never force-push.
- Keep secrets and private data out of diffs, fixtures, screenshots, terminal output and reports. If a real credential is exposed, stop using it and recommend revocation/rotation; do not repeat it.

## Environment and mutation safety

Classify every proposed command or test before running it:

1. **Read-only inspection:** source reads, status, logs with sensitive values removed, schema/flag metadata and GET-only probes.
2. **Local isolated:** unit tests, mocks, emulators and disposable local databases with synthetic data.
3. **Verified non-production:** staging/Preview only after verifying its exact project, API URL, database, auth tenant, storage, notification target and secrets source. A Vercel Preview is not inherently isolated; it can point at Production.
4. **Production read-only:** only narrowly scoped checks that expose no secrets or personal data.
5. **Consequential mutation:** production writes, migrations, policy/rule changes, flag changes, deploys, messages, payments, real orders or paid services. These require separate, explicit owner approval covering the exact action, target environment, scope and rollback/stop condition. This skill never supplies that approval.

Never infer environment from a branch name, URL label, `.env` filename, Vercel `READY` status or a test name. Verify non-secret project/database identifiers and target configuration without printing credentials. If isolation cannot be proved, treat the environment as Production and do not write.

## Diagnose before fixing

1. State the observed behaviour, expected behaviour, reproduction conditions and affected user/business boundary.
2. Reproduce safely, or state exactly why reproduction is unavailable. Preserve useful logs and exact error types without personal data or secrets.
3. Trace the owning path only as far as required: UI/action → client state → authentication → API validation/authorization → database or external service → response/read-back/UI. Identify which repository owns each boundary.
4. Form competing root-cause hypotheses. Test the cheapest discriminating hypothesis first. Distinguish confirmed root cause, likely cause and unresolved possibilities.
5. Add a regression test or diagnostic that captures the failure. Where practical, confirm the test fails for the expected reason before applying the fix.
6. Make the smallest coherent patch. Do not mask a failure with broader retries, fallback writes, weaker validation, hidden defaults or a test-only bypass.
7. If three focused diagnostic/fix attempts fail to change the evidence, stop patching symptoms and reassess the underlying model or architecture. Do not interpret three arbitrary command retries as three engineering attempts.

Do not expand to another repository just because it exists. Cross-repository inspection is required only when a real API, state, ownership, authentication, data or release boundary is part of the failing behaviour.

## Integrity, security and privacy

For a dedicated vulnerability scan, PR security review or suspicious CodeRabbit/other scanner report, invoke [LocalEats Security Review](../localeats-security-review/SKILL.md). It traces source to sink, verifies reachability, grades confidence, reproduces findings in isolated fixtures and records positive/negative regression evidence. This engineering skill still owns implementation and release gates. Do not load the security reviewer for unrelated low-risk edits.

- Server/API/database authority owns identity, shop ownership/approval, prices, quote totals, order status, payment confirmation, availability and durable persistence wherever the current architecture assigns it.
- Client state, optimistic UI, localStorage, cached reads, screenshots, HTTP 200 alone or toast text do not prove a business mutation succeeded. Require authoritative receipts/read-back tied to the correct user, shop, resource, action and revision where the API contract supports them.
- Validate on the server: input schema, authentication, ownership, role, tenant/shop scope, state transition, limits, idempotency and concurrency/revision. Test negative and cross-tenant access, not only the happy path.
- Keep Firebase Auth, Firestore, Supabase, Vercel and API environments clearly distinguished. Verify which system is authoritative for the specific operation; do not infer from a compatibility filename or old architecture note.
- Never collect/store card security codes or payment credentials. Never expose tokens, service-role keys, personal details, location trails or private order data in source, issues, prompts, logs, tests or reports.
- Apply security review proportionate to risk. For auth, payment, customer data, public APIs, admin actions or database rules, identify the relevant threat/abuse cases and applicable OWASP ASVS requirements; do not claim a full ASVS audit from a small code review.
- If a test requires real customer, merchant, GPS, notification, payment or order data, redesign it around mocks, emulators, synthetic fixtures or an approved isolated environment. Label synthetic evidence accurately.

## Data and schema changes

Treat schema, RLS/Firestore rules, auth claims, stored values and API contracts as high-risk interfaces.

- Inspect the live schema source/migrations and every affected read/write path before proposing a change. Never infer columns, grants, constraints or deployed migration state from types alone.
- Prefer additive, backward-compatible changes. For a live schema evolution, plan an expand → deploy compatible readers/writers → backfill/verify → contract sequence when the architecture permits it.
- Document data volume, lock/availability risks, tenant isolation, backfill idempotency, old-client compatibility and how partial execution is detected.
- A backup's existence is not proof it can be restored. For high-impact changes, require a verified restore/recovery path or state that release is blocked on one.
- Some data transformations cannot safely be rolled back. Define a forward-repair/reconciliation plan; do not promise rollback if it would lose writes or corrupt data.
- Never apply migrations or change Production policies/rules without explicit, scoped owner approval.

## Dependencies and software supply chain

Before adding, upgrading or replacing a dependency or external action:

- Check whether existing platform/runtime code already solves the need.
- Review maintenance/compatibility, security advisories, transitive dependencies, licence, bundle/runtime cost, install scripts and lockfile impact.
- Use the repository's package manager and lockfile; do not mix package managers or run untrusted install/postinstall scripts without understanding the consequences.
- For GitHub Actions, prefer dependency lockfiles where supported; otherwise pin third-party actions to verified full commit SHAs and inspect their permissions and secret exposure. Do not copy an unpinned action from an example without review.
- Do not upgrade to `latest` or add a paid provider as a shortcut. State the benefit, alternatives, ongoing cost and owner approval needed.

## Test and verification strategy

Choose tests from the changed risk and contract; do not run every test suite for a one-line copy change, but do not use a narrow test to certify a wider journey.

- **Unit/policy:** calculations, validation, permission and state-transition rules.
- **API/service:** request/response contract, authentication, authorization, ownership, idempotency, limits and persistence/read-back.
- **Integration:** actual boundaries between client, API and disposable services.
- **Browser/E2E:** real component/page journeys, loading/error/empty states, keyboard/responsive behaviour where changed.
- **Manual device/operational:** genuine GPS, push delivery, physical card terminal, QR/camera/printer, low-end Android, slow/interrupted network or production behaviour when the acceptance criterion depends on hardware or a deployed environment.

Discover exact commands from the current `package.json`, lockfile, repository instructions and CI workflows. Do not assume Customer and Merchant use the same scripts or test framework. Run narrow tests first, then the affected type/lint/build/integration suite. Inspect complete output, exit code and the exact commit being checked. Use `git diff --check`; inspect the final diff for accidental changes, secrets, generated files and weakened guards.

A useful regression test should fail for the defect and pass for the corrected behaviour. If it only searches source text, mocks the critical boundary away, or asserts an implementation detail, say what it does not prove. Investigate flaky tests; do not rerun until green and report only the last pass. Do not delete/relax a failing test merely to make CI green.

A green build is not security approval, release authorization, end-to-end validation or proof that a live service works. For cross-repository claims, gather evidence from every affected repository and the actual integrated boundary. Check CI status for the exact final commit SHA; a green workflow from a different commit does not count.

## Release, operations and recovery

This skill does not authorize release. Before proposing a release, re-read current release decisions and inspect the exact target commit, project, environment, API origin, database/auth tenant, feature flags, compatibility, backups, monitoring and owner approval. Dated release reports must be revalidated because flags, deployments, merchant records and service state can change.

A release plan should identify:
- what changes and which users/merchants are affected;
- prerequisites and pre-deployment checks;
- staged/canary or limited rollout only if the platform and owner approval support it;
- health, business-integrity and error signals to watch;
- explicit pause/rollback thresholds and accountable operator;
- rollback versus forward-repair limits, including schema/data effects;
- how success and recovery will be verified after the operation.

Never merge, deploy, enable Production ordering/payment/delivery/availability, change flags, apply SQL, alter auth/RLS/Firestore rules, mutate live records, send notifications, process real payments or spend money without separate explicit approval for that exact action and target.

For ongoing delivery improvement, prefer a few observed metrics over vanity dashboards. When enough reliable data exists, consider DORA's five measures—change lead time, deployment frequency, failed deployment recovery time, change fail rate and deployment rework rate—per application/service. Do not fabricate baselines or impose this instrumentation on a one-off fix.

## Completion report

Match the report to task size. For a small task: state what changed and the checks actually run. For significant work, include:

- repository, branch and exact starting/final commit SHA;
- files/components and behaviour changed;
- evidence-backed root cause, or unresolved diagnosis;
- exact commands, CI workflow/SHA and pass/fail results;
- checks not run and why, distinguishing mocks, Preview, device and Production;
- security/data/migration/dependency risks and remaining cross-repository gates;
- current state: local, branch, commit, PR, Preview, Production or enabled—never conflate them;
- explicit owner decision still required and rollback/stop condition.

Never say “fixed”, “passed”, “secure”, “end-to-end verified”, “deployed”, “live” or “ready” without fresh evidence for that exact claim. If the task is blocked, report the actual blocker and the safe work completed rather than pretending the task finished.
