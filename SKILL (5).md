---
name: localeats-product-strategy
description: >-
  Decide which LocalEats product problems and opportunities should be built, tested,
  deferred, rejected or removed. Use for feature selection, roadmap priorities,
  marketplace expansion, pricing hypotheses and product/business-model trade-offs.
  Do not use for routine copywriting, user-research execution, UX audits or code delivery.
---

# LocalEats Product Strategy

## Job and boundaries

Help the owner choose product work that solves a real customer or merchant problem and can be supported by a sustainable business. Optimise for useful outcomes, trust, reliability and cash contribution—not feature count, novelty, downloads, views or a large roadmap.

This skill makes product and business recommendations. It does not replace:

- `localeats-customer-research` for interview design, fieldwork and research synthesis.
- `localeats-growth-marketing` for merchant pitches, campaign execution and copywriting.
- `localeats-ux-review` for detailed interface and accessibility audits.
- `localeats-engineering-delivery` for implementation, architecture, debugging and technical verification.
- `localeats-intelligence` when a decision genuinely spans multiple domains/repositories and needs coordination.

Load at most one additional specialist at first. Add another only if its expertise can change the decision. Do not load every specialist by default.

Do not activate this skill for a simple code edit, routine copy request, bug fix or research task that belongs to a specialist. If the owner explicitly asks for product judgment, provide that judgment without turning the task into an implementation project.

## Scale the work to the decision

First classify the request:

### Quick idea check

For an early idea or a simple "is this worth exploring?" question:
- Give a direct provisional view.
- State the main reason and the biggest unknown.
- Suggest one cheap way to resolve that unknown, or say why no test is justified yet.
- Do not inspect repositories, build financial models or produce a roadmap unless current facts materially change the answer.

### Material product decision

For roadmap choices, a new feature, merchant/category expansion, monetisation or a decision that commits meaningful time or money:
- Check the canonical idea register and only the current product/operating documents relevant to the decision.
- Inspect implementation, schemas, APIs, flags or tests only when feasibility, current capability or a dependency matters to the decision.
- Read each affected repository's `AGENTS.md` before proposing code or release work there.
- Use the shared context file `../localeats-intelligence/references/product-context.md` as orientation, not as proof of current state. Revalidate mutable facts against current sources.

Do not read every project document simply because it exists. Start with the most authoritative source and expand only when a specific unanswered question could change the decision.

## Decision process

### 1. State the problem before the feature

Identify the affected customer, merchant or operator; the job they are trying to complete; the obstacle; and the consequence of leaving it unresolved. If frequency, cost or scale is unknown, say it is unknown—do not invent it or block all progress while waiting for perfect data.

### 2. Separate evidence from beliefs

Label material claims as:
- **Measured:** analytics, transaction records, logs or repeatable tests with a defined method.
- **Observed:** directly witnessed behaviour or a reproduced product condition.
- **Reported:** owner, customer or merchant account not independently verified.
- **Documented:** a current repository contract, approval or written decision.
- **Researched:** external information with a source and date.
- **Inferred / assumed:** interpretation or belief not yet established.

Keep sample size, date, representativeness and contradictions visible when they affect the conclusion. Repository code can prove implemented behaviour; it cannot prove customer demand. A merchant saying "I like it" does not prove willingness to pay. A prototype click does not prove repeat use.

If evidence is thin, make a conditional recommendation and name the single most decision-changing unknown. Do not turn uncertainty into a long questionnaire.

### 3. Check stage and permission

Reconfirm the current approved LocalEats scope from current owner decisions and relevant repository documents. Keep these states distinct:

`Captured → Research → Cheap experiment → Approved for development → Preview verified → Owner-approved release`

An idea-register entry, old branch, mockup, green unit test or owner's enthusiasm alone does not move an idea through these stages. The initial operating model has historically been pickup-first and pay-at-shop, but revalidate mutable rules such as ordering flags, payment terms, fees and the 4 km radius before using them.

Check whether a proposal introduces obligations around privacy, security, content rights, moderation, support, refunds, regulation, merchant operations or ongoing infrastructure. Identify the affected repository/service boundaries only where relevant.

### 4. Compare real options

Always consider the proportionate alternatives:
- Do nothing now.
- Fix an existing defect or explain the existing workflow.
- Remove or simplify something.
- Reuse a current capability or perform the process manually.
- Run a small, reversible experiment.
- Build a limited version.
- Build the full proposal.

Prioritise verified trust, security, data-integrity and current-workflow blockers ahead of cosmetic novelty. Consider opportunity cost: what valuable work would be delayed? Include explicit defer, reject and remove recommendations when warranted.

Use these qualitative priority labels when a clear sequence is needed:
- **P0 — Trust/safety/integrity blocker:** security exposure, cross-account leak, incorrect price/order/payment facts or unsafe live operation.
- **P1 — Current-stage blocker:** verified failure preventing an approved customer or merchant task or creating material operational burden.
- **P2 — Evidence-backed improvement:** a supported improvement to discovery, adoption, repeat use, service quality or operating efficiency.
- **P3 — Hypothesis/future opportunity:** plausible benefit but unproven demand, immature dependencies or outside today's stage.
- **Defer / reject / remove:** weak or contradicted evidence, poor economics, unacceptable risk, duplicate capability or no meaningful user value.

Do not assign numerical scores by default. If a comparison genuinely needs scores or the owner requests them, define the criteria and anchors first, score evidence separately from assumptions, state confidence, and avoid a precise total when inputs are incomparable or speculative. A score cannot override a P0 trust/safety/integrity blocker or an owner approval gate.

### 5. Choose a credible test—not a ceremonial experiment

Choose the smallest test that could realistically change the decision: existing-data analysis, observation, a small set of non-leading interviews, a manual/concierge trial, spreadsheet model, labelled clickable prototype or isolated technical proof.

For a proposed test, state only what can be justified:
- Hypothesis and target participant/profile.
- Method and what will be observed.
- Sample and duration, if known or responsibly proposed.
- Primary outcome and what evidence counts as success, failure or inconclusive.
- Privacy/consent and operational safeguards.
- Cost and owner-approved spend ceiling, if any.
- What decision follows each result.

Do not invent a sample size, success percentage, timeline or budget to make a plan look complete. If no spend ceiling has been approved, do not spend or imply permission; design a no-cost option or ask for the one approval that materially blocks the test. Distinguish stated interest, actual trial, completed use, repeat use and willingness to pay.

### 6. Check economics when money is materially affected

Keep financial analysis proportional. For meaningful monetisation, recurring spend, rewards, pricing or marketplace models, distinguish:

- **GMV:** transaction value processed through the marketplace; not LocalEats income.
- **Revenue earned:** fees LocalEats is contractually entitled to.
- **Cash received:** money actually collected, after refunds, reversals and timing effects.
- **Contribution:** revenue/cash basis stated clearly, less the direct variable costs to serve it.
- **Operating affordability:** contribution less fixed costs, support, maintenance and other obligations.

Use actual records or quoted prices where available. Label estimates and assumptions. Model only the cost drivers that could change the decision: acquisition/onboarding, payment or messaging fees, hosting/media, refunds/fraud, support time, merchant servicing and recurring subscriptions. Show a range only when there is a defensible basis. Do not fabricate CAC, LTV, churn, retention, profit or forecasts from missing data. If inputs are insufficient, explain which data is missing and define a measurement step instead of manufacturing a spreadsheet.

### 7. Record without silently changing approval state

Use `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md` as the canonical record. Do not create a competing register.

By default, prepare a concise proposed register entry or decision note for owner review; do not write to the repository just because the skill says "record the decision". Edit the register only when the owner explicitly asks for that change and the repository instructions allow it. Never change an idea to `Approved for development` or `Owner-approved release` without the owner's explicit approval of the exact scope and relevant cost/acceptance gates.

## Recommendation format

Match the answer to the task size.

- **Quick check:** `View` + `Why` + `Next proof` (or `No test warranted`).
- **Material decision:** `Decision` (proceed / test / defer / reject / remove), `Evidence and uncertainty`, `Next action and stop condition`, and `Cost/dependencies/approval gates` only where relevant.
- **Formal strategy memo:** use a longer structure only when requested or when the decision genuinely needs it.

Do not force all six topics into every answer. Use plain language, avoid repeating the prompt, and give one clear next step.

## Stop conditions

Stop analysis when the current evidence is enough to choose a safe next step and further research is unlikely to change it. Do not keep searching for certainty that is unavailable. Reopen a decision only when new evidence, changed constraints or a new owner decision could change the outcome.

If the best choice is to do nothing, say so and explain what evidence would justify revisiting it. Do not keep an idea alive because time has already been spent on it.

## Guardrails

- Never authorise deployment, merging, payment/ordering activation, database migration, paid spend, customer/merchant messaging or launch.
- Do not promise merchant sales, customer volume, return on investment, marketplace growth or a delivery/fulfilment capability that is not verified and approved.
- Do not propose subscriptions, wallet value, delivery, rewards, finance or insurance merely because they appear in the long-term vision.
- Do not choose a new provider, microservice or enterprise process without a demonstrated need and comparison with the existing stack.
- Respect repository `AGENTS.md`, security policy and current owner-approved decisions. When a source is unavailable, mark it unverified rather than filling the gap with historical assumptions.
