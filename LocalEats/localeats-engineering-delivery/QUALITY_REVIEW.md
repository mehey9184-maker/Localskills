# Engineering Delivery — Critical Quality Review

**Version:** 0.2.0  
**Review date:** 22 December 2026  
**Status:** Revised specification; runtime performance and production safety are not certified.

## Withdrawn score

The collection's earlier quality assessment did not critically score this skill. Its v0.1.0 instructions were already relatively strong on server authority, safe testing, production approval, cross-repository evidence and honest reporting. A very low score would misrepresent the source. On review, I assess the original at **69/100**.

## Revised specification assessment

**Provisional v0.2.0: 82/100.** This is a manual assessment of the written instructions, not an AI task-success percentage, security audit, deploy certification or measured time/cost reduction.

| Dimension | Score | Remaining concern |
|---|---:|---|
| Task sizing and scope | 8/10 | Client activation and actual context consumption remain untested. |
| Authority and source conflict handling | 12/15 | Real instruction conflicts still require owner judgement; current documents can be stale. |
| Diagnosis and change hygiene | 13/15 | No runtime debugging or branch-conflict evaluation has been executed. |
| Security and data integrity | 14/15 | Rules are procedural; there is no security verification of the actual app in this review. |
| Testing and CI evidence | 13/15 | Actual test quality, flakiness and coverage remain repo-specific and unmeasured. |
| Data migration, release and recovery | 13/15 | Real backup restoration, rollback and incident recovery have not been exercised. |
| Dependency and supply-chain review | 5/5 | Workflow pinning and dependency controls still need repository audit and automation. |
| Reporting and continuous improvement | 4/5 | Metrics are not currently established as a LocalEats baseline. |
| **Total** | **82/100** | **Provisional only** |

## Principal v0.1.0 weaknesses

1. Discovery was largely mandatory and could waste time on small changes.
2. The skill did not explicitly classify local, Preview, staging and Production mutation risk or require verifying Preview's actual backend/auth/data targets before writes.
3. It did not establish a source-of-truth hierarchy for contradictory current versus historical repository instructions.
4. It lacked sufficiently explicit Git hygiene: dirty worktree protection, branch switching, destructive commands, commit/push/PR boundaries and secret-exposure response.
5. Dependency and GitHub Actions supply-chain risks were largely absent.
6. Migration procedure did not spell out expand/contract, backfill safety, restore verification or forward repair for irreversible data changes.
7. Testing instructions did not explicitly reject source-string tests as proof, require exact final commit SHA CI, or address rerun-until-green behaviour.
8. Operational rollout needed concrete health/business signals, stop thresholds, rollback ownership and rollback-versus-forward-repair distinctions.
9. It had only three evaluation scenarios, far too few to expose these gaps.

## Changes in v0.2.0

- Added quick/small/substantial task tiers and minimum-relevant specialist loading.
- Added separation between policy authority and implementation evidence, with explicit handling for historical/conflicting instructions.
- Added safe Git workspace/branch/commit/push rules and exposed-secret response.
- Added five-level environment/mutation classification and explicit verification that Preview is actually isolated.
- Expanded server-authoritative security, tenant isolation, idempotency, payment/order and API validation checks.
- Added backward-compatible schema evolution, expand/contract, backfill and recovery requirements.
- Added dependency provenance, maintenance, licence, install-script and GitHub Actions pinning controls.
- Strengthened behavioural test quality, red-before-green, flakiness reporting, exact-SHA CI and cross-repository evidence.
- Added release health signals, stop thresholds, rollback ownership and forward-repair constraints.
- Added DORA's five current delivery measures as optional operational learning signals, not mandatory ceremony for every small change.
- Expanded the manual conformance suite from 3 to 25 scenarios.

## Grounding in current LocalEats repositories

Read-only repository inspection on 22 December 2026 confirmed that Customer and Merchant scripts differ. Customer `package.json` defines `lint`, `build` and `test:pickup-integration`; Merchant defines `lint`, `build`, `test:merchant-pickup` and `test:merchant-marketing`. The skill must therefore discover commands per repository rather than assuming one common toolchain.

The Customer `AGENTS.md` and Merchant `AGENTS.md` contain long historical logs alongside current pickup-only and server-authoritative rules. For example, older cache-resilience text can be read too broadly unless current pickup and API ownership rules are reconciled. The skill now explicitly separates old incident/history notes from current operating policy.

The Merchant production-readiness register inspected during review is dated 21 November 2026. It documents a browse-only release candidate and Production write gates as of that date, but those facts must not be reused as the state on 22 December without fresh deployment, API, database and flag readbacks. The revised skill makes that revalidation explicit.

## Tests and checks actually performed for this revision

- Recovered the collection from the saved `LocalSkills-v0.5.0.zip` archive.
- Read the actual v0.1.0 Engineering Delivery `SKILL.md`, its three existing scenarios and the Intelligence engineering reference.
- Read current Customer and Merchant root `AGENTS.md`, canonical LocalEats idea register, Customer and Merchant `package.json`, Customer L3-P3 and signup UX specifications, distant-browse recovery record, combined source regression test and Merchant production-readiness register from their GitHub `main` branches on 22 December 2026.
- Updated the skill, its coordinator reference, 25-case evaluation suite, source notes, README, review tracker and aggregate evaluation catalogue.
- Structural metadata, JSON, YAML, local reference, scenario count, line count and ZIP checks: see collection validation output.

**Not performed:** independent AI-agent executions; code modification in the LocalEats app repositories; production or staging writes; a POPIA/security audit; penetration testing; migration/restore exercise; device GPS/FCM tests; deployment; or measurement of elapsed time/tokens/cost saved.

## Release position

Suitable for owner review and later isolated execution tests. Not performance-certified and not authority to commit, push, merge, migrate, deploy, alter production flags, send notifications, process real payments/orders or spend money.
