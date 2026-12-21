# LocalEats engineering, reliability and release discipline

Use `../localeats-engineering-delivery/SKILL.md` for engineering work. Load only when implementation, diagnosis, API/data/auth/security, dependencies, tests, migration, CI/CD or release work is in scope. Do not duplicate the specialist workflow here.

## Coordinator handoff

Before handing off, state the user-visible problem, affected repository/service, expected outcome and known safety boundary. The Engineering Delivery skill decides how much discovery is justified. Do not require it to inspect every repository for a bounded fix.

## LocalEats engineering facts that must be rechecked

- Customer and Merchant repositories have different package scripts, runtime dependencies and test suites; discover commands in each current `package.json` and CI workflow.
- Customer, Merchant, API, Firebase Auth/Firestore, Supabase and Vercel are distinct boundaries. Confirm which service owns the specific operation and verify target configuration; never infer from a filename or old diagram.
- Customer and Merchant root `AGENTS.md` files include historical incident/release notes as well as current rules. Reconcile contradictions; old cache or fallback language must not override current server-authoritative identity, ownership, price, order, payment or persistence rules.
- A Preview can point at Production. Verify API, database, auth, storage, notification and flag targets before any write; if isolation is not proven, use mocks or read-only checks.
- LocalEats's dated production readiness records are snapshots, not current live truth. Recheck deployed commit, domain/API behaviour, flags, merchant readiness and owner approvals before release.
- Current operating permission is pickup-first and pay-at-shop unless a newer explicit owner decision is verified. Never infer authorization for delivery, online payments, subscriptions, real orders, migrations or Production activation from old code, retained routes, synthetic tests or a green deployment.

## Decision and evidence boundary

The skill may diagnose, implement within the requested branch/scope and run safe verification. It does not itself authorize commit/push, PR merge, deployment, Production data/security changes, order/payment/notification activity or spending. Report exact repository, branch, commit, commands, outcomes and what remains unverified. A passing build/mock/Preview is not end-to-end or Production proof.
