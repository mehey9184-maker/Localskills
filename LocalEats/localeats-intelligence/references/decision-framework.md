# LocalEats decision and prioritisation framework

Read this only for a consequential product, roadmap, investment, operating-model or commercial decision. Do not use it to burden a simple edit or routine task.

## 1. Establish the problem and evidence

Record, briefly:

- Who is affected: customer, merchant, operator or LocalEats team?
- What are they trying to do, and what currently prevents it?
- What happens if nothing changes?
- What evidence supports the problem?

Label evidence as **observed**, **measured**, **customer/merchant reported**, **documented**, **researched**, **inferred** or **assumed**. Include sample size, date and bias where relevant. A request, opinion, prototype click or single interview is not proof of demand.

Do not convert a feature request directly into a build task. First check whether a defect fix, clearer wording, removal, reuse or manual workaround solves the problem.

## 2. Check stage, permission and strategic fit

Confirm the current approved LocalEats operating scope from current repository documents and owner decisions. Separate future ambition from currently implemented and approved capability.

Ask:

1. Does this improve customer trust, merchant value, reliability, operational efficiency or sustainable economics?
2. Does it fit the current stage?
3. Is it authorised, or is it only an idea?
4. What dependencies, support obligations, legal/security reviews or operational capacity are required?
5. What higher-value work would be delayed?

Do not treat an entry in the idea register as approval to build, spend or launch.

## 3. Priority order

Use these qualitative levels; do not assign numerical scores unless requested and supported by comparable evidence.

- **P0 — Trust, safety or data-integrity blocker:** security exposure, incorrect price/order/payment facts, cross-account leak, lost/duplicated orders, unsafe live operation or misleading customer claim.
- **P1 — Current-stage core-workflow blocker:** a verified defect preventing an approved customer or merchant task, or creating material support burden.
- **P2 — Evidence-backed improvement:** measured or directly observed reduction in friction/cost, or improved discovery, merchant adoption, repeat use or operating efficiency.
- **P3 — Experiment/future opportunity:** plausible benefit but unproven demand, immature dependencies or outside current stage.
- **Defer / reject / remove:** weak or contradicted evidence, poor economics, unacceptable risk, duplicate capability, excessive maintenance burden or no meaningful user/owner value.

P0 safety and integrity issues are not traded away by a feature score. Owner approval gates are not overridden by a high priority.

## 4. Compare options without fake precision

Compare the real alternatives, including:

- Do nothing for now.
- Fix the existing defect.
- Remove or simplify an existing step/feature.
- Reuse existing capability.
- Run a manual or read-only experiment.
- Build the smallest reversible version.
- Build the full proposal.

For each meaningful option, state evidence, expected benefit, risk, one-off effort, ongoing cost/support, dependencies, reversibility and what it displaces. Prefer a qualitative conclusion when estimates are weak.

If numeric scoring is explicitly useful, define the anchors before scoring:

- **5:** direct, recent and relevant evidence of substantial impact or risk reduction.
- **4:** strong evidence, with one material uncertainty.
- **3:** plausible benefit, but not yet validated with real users or operating data.
- **2:** weak, indirect or small expected benefit.
- **1:** unsupported, marginal or poorly matched to the current stage.

Score each criterion separately and attach its evidence. Mark assumptions as assumptions. Show confidence separately from impact. Do not compute an aggregate score where criteria are not comparable, estimates are speculative, or a safety/approval gate determines the outcome. RICE and similar formulas are cross-checks, not decision-makers.

## 5. Choose the cheapest credible proof

For unproven ideas, use the smallest experiment capable of changing the decision:

1. Check existing product evidence and external facts that matter.
2. Interview a small, relevant sample using non-leading questions.
3. Run a manual or spreadsheet-based service test.
4. Use a clickable/read-only prototype with clearly labelled sample data.
5. Run an isolated technical proof with mocks, emulators or disposable data.
6. Consider a limited Preview/pilot only after security, isolation, consent, owner and operational gates are explicit.

Before an experiment, define: hypothesis, participant profile, method, sample, duration, maximum spend, primary metric, success threshold, stop threshold, privacy/consent approach and decision that follows. Do not imply a small sample is representative.

## 6. Commercial viability and cash, not vanity metrics

Use this section when a feature, price, campaign, provider or operating model could materially affect money. Keep it lightweight for small tasks.

Distinguish:

- **GMV:** total transaction value passing through the marketplace; not LocalEats revenue.
- **Revenue earned:** fees or other income LocalEats is contractually entitled to.
- **Cash collected:** money actually received, net of refunds, reversals and timing delays.
- **Contribution:** collected/recognised revenue less directly variable costs required to serve it.
- **Operating result:** contribution less fixed monthly costs, ongoing support and other operating expenses.

Estimate only relevant items:

- One-off build, integration, onboarding and launch costs.
- Monthly fixed costs: hosting, database, monitoring, subscriptions, domains and minimum provider fees.
- Variable costs: payments, messaging, media storage/egress, refunds, support, fulfilment and fraud losses.
- Acquisition costs and merchant onboarding/support time.
- Retention, repeat use, churn, failed/cancelled orders and refund effects where data exists.
- Cash collection timing and working-capital needs.

Show low/base/high cases and identify the variable that most changes the conclusion. Calculate break-even only from explicit assumptions. Do not forecast LTV, CAC, churn or retention without a defensible measurement method. If there is no reliable data, say so and design a measurement test instead of filling gaps with guesses.

For paid services or experiments, compare free/current-stack options, estimate recurring burden and set a hard spend ceiling only when the owner supplies or approves it. Do not assume the business can afford a subscription because a future revenue target looks attractive. The product must eventually demonstrate cash contribution after operating costs.

## 7. Decision and register discipline

For a material idea, record:

```md
ID / name:
Problem and affected user:
Evidence, date and confidence:
Expected outcome / metric:
Options considered, including do nothing/remove:
Decision and priority:
Cheapest validation / acceptance threshold:
One-off and recurring cost assumptions:
Risks, dependencies and required approvals:
Owner, date and exact approval scope:
Stop/rollback condition:
Result and next decision:
```

Update the canonical `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md`; do not create a competing register. Do not change an idea to Approved unless the owner explicitly approved the scope, cost ceiling and acceptance criteria.

## 8. Roadmap discipline

Communicate outcomes, sequencing, dependencies, measurable acceptance evidence and explicit non-goals. Do not manufacture delivery dates from unknown capacity. Revisit a decision only when new evidence, changed constraints or an owner decision warrants it. Do not keep work alive solely because effort has already been spent.
