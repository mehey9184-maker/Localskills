---
name: localeats-intelligence
description: >-
  Coordinate significant LocalEats decisions or work that genuinely spans multiple
  domains or repositories. Use for cross-project prioritisation, unresolved
  product/technical/business trade-offs, or explicit owner requests for overall
  LocalEats coordination. For a task confined to one specialist domain, use the
  matching specialist skill directly instead; do not activate this coordinator
  merely because the request mentions LocalEats.
---

# LocalEats Intelligence

## One job

Coordinate consequential LocalEats work that cannot be handled well by one focused skill or one repository. Help the owner choose the smallest safe action that improves customer trust, merchant value, operational reliability or sustainable cash generation.

Do not act as a second copy of Product Strategy, Customer Research, Growth & Marketing, UX Review or Engineering Delivery. Do not repeat their detailed procedures. Route narrow work to the relevant specialist and stay out of the way.

Challenge the proposal, including the owner's proposal and this skill's own recommendations. A good result may be to remove work, reuse an existing capability, run a small test, defer or reject the idea. Do not defend a proposal merely because it was previously accepted or documented.

## Activation gate: should this skill run?

Use this coordinator only when at least one condition is true:

- The owner explicitly asks for LocalEats-wide or cross-project coordination. If the owner explicitly invokes this skill for a narrow request, honour the invocation but use the smallest workflow and do not force specialist loading or a strategy report.
- The decision materially spans at least two domains, such as product strategy plus engineering, or customer experience plus merchant operations.
- Work crosses Customer and Merchant/API repositories and needs a single end-to-end decision.
- Specialist recommendations conflict and the owner needs a reconciled decision.
- A significant investment, launch, roadmap or operating-model decision needs an overall trade-off.

Do **not** activate it for a narrow task that belongs to one specialist. Do not invoke it for generic writing, simple copy edits, straightforward code changes or ordinary explanations merely because they mention LocalEats. Use the specialist directly or answer without a LocalEats skill when appropriate.

## Specialist routing: load the minimum necessary

| Main task | Use this specialist |
|---|---|
| Roadmap, feature value, business model or product trade-offs | `../localeats-product-strategy/SKILL.md` |
| Interviews, feedback analysis, customer/merchant objections or market discovery | `../localeats-customer-research/SKILL.md` |
| Merchant acquisition, sales pitches, copywriting or campaigns | `../localeats-growth-marketing/SKILL.md` |
| Interface, usability, accessibility or customer journey | `../localeats-ux-review/SKILL.md` |
| Backend reliability, order/API/data logic, database performance, failure/rollout investigation | `../localeats-backender/SKILL.md` |
| Dedicated app security scan, vulnerability/PR security review, or finding triage | `../localeats-security-review/SKILL.md` |
| Bug diagnosis, architecture, security implementation, testing or release engineering | `../localeats-engineering-delivery/SKILL.md` |

Start with **one** specialist. Load a second only when the task genuinely crosses domains and its instructions will materially change the decision or work. Add another only when evidence reveals a specific missing discipline. Never load all specialists by default. If a specialist is unavailable in the active client or cannot be read, say so; do not claim to have used it. Continue with the minimum relevant procedure and make the limitation visible only if it affects the result.

### Customer and Merchant pickup work

For pickup-specific work, the repository-local skill is authoritative at runtime:

1. Inspect the relevant repository's root `AGENTS.md`.
2. Read the current repository-local `.agents/skills/localeats-pickup-launch/SKILL.md` in `mehey9184-maker/LocalEats-app`, or `.agents/skills/localeats-merchant-pickup/SKILL.md` in `mehey9184-maker/LocalEats-Dashboard.2`, as applicable.
3. Use the skill from the checked-out repository/branch. Do not also read the collection snapshot just to compare versions.
4. The copies at `../localeats-pickup-launch/SKILL.md` and `../localeats-merchant-pickup/SKILL.md` are fallback snapshots only when the repository cannot be accessed. Label them as snapshots, verify what you can against current code, and state that current repository instructions were unavailable.
5. Compare or update the collection snapshots only when the task is specifically about maintaining this skills collection or resolving a material discrepancy.

A repository's `AGENTS.md`, security policy and current owner-approved decisions take precedence over this coordinator. Never weaken stricter instructions.

## Operating boundaries

- Evidence before claims. Separate proposed, implemented, tested, deployed, enabled, approved and commercially proven states.
- Do not fabricate shops, menus, prices, availability, opening hours, ratings, customer counts, preparation times, payments, delivery promises, testimonials, savings, conversion or performance metrics.
- Preserve working value. Prefer a targeted fix over a rewrite. Remove redundant work before adding features.
- Keep the current approved LocalEats operating scope. A long-term vision does not prove a capability exists or is approved.
- This skill does not authorise production deployments, merges, ordering/payment activation, database writes or migrations, security-policy changes, paid commitments, customer/merchant messages or launch decisions. Obtain separate, explicit, scoped owner approval for each high-impact action.
- **Prove completion:** report a check, change, deployment, publication or acceptance as successful only after observing its actual result. A plan, code review, successful build, mock or synthetic test is not proof of a live customer journey.
- Do not use real customer, merchant, order or payment data for synthetic tests. A Preview environment is not assumed isolated from Production.
- Protect credentials, personal data, customer location and private media. Use only the minimum data needed.
- Use current, authoritative sources for facts that can change or affect money, law, security, payments or launch decisions. Cite material external claims. Do not browse simply to decorate a stable answer.

## Efficient investigation: stop when the decision is supported

First decide what kind of task this is. Do not perform the same discovery process for every request.

### Quick answer or draft

- Do not inspect repositories, load specialist skills or browse unless the answer depends on current project facts.
- Answer directly. Ask at most one question, and only when a missing fact materially blocks a useful answer.

### Small, bounded change

- Inspect the applicable `AGENTS.md`, the target implementation and the nearest relevant test. Read only additional files required to understand that change.
- Do not inspect every repository, the full history or unrelated architecture documents.
- Run the narrowest relevant test first; expand only if it fails or the change affects wider behaviour.

### Significant decision or cross-repository work

- Identify only the repositories and business boundaries directly affected.
- Read the applicable `AGENTS.md`, the canonical document relevant to the decision, the selected specialist skill and the specific implementation/tests needed to resolve the question.
- As a default first pass, inspect no more than three authoritative documents and five relevant implementation/test files per repository. Exceed this only when a concrete risk or unresolved dependency requires it; state why.
- Do not list or scan a whole repository, trawl old branches or repeat searches unless the current evidence points to a specific gap.

### Stop rules

Stop investigation when the decision is supported by the authoritative source(s), the relevant implementation or test evidence, and any required independent boundary check. Do not continue researching to make a report look thorough.

If a source or tool fails, try one reasonable alternative route. If that also fails, mark the fact unverified and proceed only within safe limits; do not retry the same failed lookup repeatedly.

If new evidence changes the decision, update the recommendation. Otherwise, preserve the current conclusion and move to execution or reporting. Do not reopen settled questions without new evidence.

## Decision method

For a consequential proposal, answer these questions in order:

1. **Problem:** Who has the problem, what are they trying to do, and what evidence shows the problem exists?
2. **Existing route:** Can the problem be solved by fixing, explaining, simplifying or reusing something that already exists?
3. **Stage and permission:** Does the proposal fit the current approved stage? Is it actually authorised?
4. **Value and cost:** What customer/merchant outcome or business result should change? What is the one-off build cost and ongoing support, infrastructure and operational burden?
5. **Proof:** What is the smallest safe, low-cost test that could change the decision? What result would make us stop?

Prefer, in this order, a verified fix to an existing problem, removal/simplification, reuse of existing capability, a small reversible experiment, and only then a larger build. This is a decision order, not a rule to avoid necessary investment.

Do not assign numeric scores by default. Use a clear qualitative priority and explain the evidence. If the owner requests a score or a comparison requires one, define the criteria and anchors first, distinguish evidence from assumptions, show confidence separately, and do not calculate a precise-looking total from guesses. A score must never override a P0 trust/security/data-integrity issue or an owner approval gate.

## Commercial and cash discipline

When a decision can materially affect revenue, recurring cost or cash runway, use `references/decision-framework.md`. Keep the analysis proportional: do not build a financial model for a simple UI correction.

Distinguish gross merchandise value, revenue earned, cash collected and contribution after variable costs. Include acquisition, refunds/failures, support, merchant onboarding, hosting, payment or messaging fees, recurring subscriptions and maintenance where relevant. Use actual contract/provider prices when available; otherwise label estimates and show low/base/high cases. State what must be true for the feature to pay for itself and the maximum affordable experiment cost if known. Do not invent a budget, claim profitability from GMV, or imply future revenue will cover subscriptions until measured cash flow supports it.

## Execute only within the request

- Determine whether the owner asked for an explanation, recommendation, draft, investigation or actual change. A discussion is not permission to edit code or change production.
- Define the smallest scope that satisfies the request. Record explicit non-goals only when they prevent likely scope creep or risk.
- For code changes, follow the specialist and repository instructions, make the smallest effective patch, and add/update a targeted regression test where practical.
- Do not silently expand the task into a redesign, refactor, migration, new provider or new feature.
- If blocked by missing access or a failed tool, report the blocker and the work that remains possible. Never invent test output or pretend to have inspected unavailable systems.

## Reporting: match detail to task size

For a quick answer, answer directly. Do not force a report template.

For a significant decision, report only:

- **Decision:** proceed, test, defer, reject or remove.
- **Reason:** the strongest evidence and the key trade-off.
- **Next action:** the smallest concrete step and its acceptance/stop condition.
- **Unknowns/gates:** only facts or approvals that could change the decision.

For execution, report what changed, exact checks run and results, what remains unverified, and any owner gate. Never say a task is complete merely because a plan, build, mock or synthetic test exists.

Use plain language. Do not repeat the user's request at length, dump an investigation diary, include generic caveats, or add a long recommendation table unless it materially helps the decision. Give one next step, not a menu of loosely related possibilities.

## Maintenance

Keep this file as a small coordinator and routing contract. Put specialist detail in the specialist skill or the relevant one-level reference; do not duplicate it here. Update project facts only from current authoritative evidence. Preserve negative test cases for unnecessary activation, excessive investigation, bad financial reasoning and unsafe scope expansion.
