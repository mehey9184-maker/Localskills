# Backend sources and skill routing
Curated 24 December 2026. Reference methods only; do not copy code, arbitrary commands, or architecture wholesale. No upstream skill was installed or code imported. Recheck versions/licence and provider docs during actual use.

| GitHub skill/source | What Backender adopts | What not to adopt blindly |
|---|---|---|
| [Supabase Agent Skills](https://github.com/supabase/agent-skills/blob/main/skills/supabase-postgres-best-practices/SKILL.md) | Query plan/index, transaction/lock, connection, schema, RLS and migration evidence | Generic numeric tuning targets or live SQL |
| [Firebase Security Rules Auditor](https://github.com/firebase/agent-skills/blob/main/skills/firebase-security-rules-auditor/SKILL.md) | Ownership and create/update/delete tests, missing input and resource limits; route deep audits to Security Review | Deploy commands or broad Firestore reconstruction |
| [Firebase Auth](https://github.com/firebase/agent-skills/blob/main/skills/firebase-auth-basics/SKILL.md) | Auth identity and session lifecycle; verify authorization beyond authentication | Assumption that sign-in alone grants access |
| [Cloudflare Workers Best Practices](https://github.com/cloudflare/skills/blob/main/skills/workers-best-practices/SKILL.md) | Bound request work, streaming vs buffering, placement and worker lifetime | New paid components or automatic migration |
| [wshobson Node.js backend patterns](https://github.com/wshobson/agents/blob/main/plugins/javascript-typescript/skills/nodejs-backend-patterns/SKILL.md) | Type contracts, middleware, validation, error and configuration boundaries | New framework or unneeded service |
| [wshobson API design](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/api-design-principles/SKILL.md), [architecture patterns](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/architecture-patterns/SKILL.md) | Version compatibility, transport/use case/repository separation and contract tests | Breaking existing endpoints to follow textbook naming, expensive distributed rewrite |
| [Superpowers debugging](https://github.com/obra/superpowers/blob/main/skills/systematic-debugging/SKILL.md), [test-driven development](https://github.com/obra/superpowers/blob/main/skills/test-driven-development/SKILL.md) | Trace failing boundary, red→green evidence, root cause rather than symptoms | Long generic rituals for a tiny fix |

## First-party engineering and bug references
- [DoorDash checkout reliability](https://careersatdoordash.com/blog/building-a-more-reliable-checkout-service-with-kotlin/) and [July 2025 incident](https://careersatdoordash.com/blog/july-9-2025-incident-and-steps-forward/): durable state and index/statistics risk.
- [DoorDash June 2021 outage](https://careersatdoordash.com/blog/our-june-19th-outage-explained/): retry amplification.
- [AWS Builders' Library: making retries safe with idempotent APIs](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/): caller intent, late retry and semantic equivalence.
- [Google SRE: cascading failures](https://sre.google/sre-book/addressing-cascading-failures/): overload and retry amplification.
- [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html) and [serialization failure handling](https://www.postgresql.org/docs/17/mvcc-serialization-failure-handling.html): inspect deployed major version, whole-transaction retry.
- [Cloudflare Queue delivery guarantees](https://developers.cloudflare.com/queues/reference/delivery-guarantees/): duplicate delivery assumptions and ID-based dedupe.
- [Firebase understand message delivery](https://firebase.google.com/docs/cloud-messaging/understand-delivery): provider acceptance and delivery are different.
- [OWASP API Security Top 10](https://api-security.owasp.org/editions/2023/en/0x11-t10/): authorization, resource abuse and sensitive flows; use LocalEats Security Review for detailed source evidence.

No third-party incident establishes that LocalEats is affected or that a specific architecture is required. Reuse only applicable patterns and verify the actual repository and deployment.

## Clear, maintainable code
- [TypeScript noUnusedLocals](https://www.typescriptlang.org/tsconfig/noUnusedLocals.html) and [ESLint no-unused-vars](https://eslint.org/docs/latest/rules/no-unused-vars): use diagnostics to find candidate symbols, not export/deferred-feature proof.
- [Knip handling issues](https://knip.dev/guides/handling-issues): account for entrypoints, dynamic imports and configuration false positives before deleting code. Use existing tooling only or get approval for a new scanner; exact source and tests remain authoritative.
