# Source and synchronization note

The source application repository remains authoritative. The reviewed collection snapshot was copied from:

`mehey9184-maker/LocalEats-Dashboard.2/.agents/skills/localeats-merchant-pickup/SKILL.md`

- Source repository: `mehey9184-maker/LocalEats-Dashboard.2`
- Branch checked: `main`
- Review date: 2026-12-22
- Original source skill blob SHA: `607d8f779a607b8ce2b2e0d7f382857e2e7cbc06`
- Revised collection skill: `localeats-merchant-pickup` v0.2.0

The v0.2.0 revision is maintained in the separate `LocalSkills` collection. It has **not** been written back to the Merchant application repository. Before using the collection copy at runtime, compare it with the repository-local skill, current `AGENTS.md`, branch and implementation. Do not assume this snapshot automatically receives future application changes.

The 2026-12-22 review inspected the current main-branch Merchant instructions, functionality documentation, pickup policy, command recovery, authenticated Merchant API adapter, order workflow, pickup action UI, Orders Management, focused pickup/handover tests, package scripts, and dated availability/zero-fee/release-readiness records. The separate API repository's live/deployed contract and real Production behaviour were not independently re-certified as part of this Merchant-skill review.
