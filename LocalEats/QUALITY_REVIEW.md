# LocalEats Skills — Quality Review

**Collection version:** 0.8.0  
**Review date:** 2026-12-22  
**Reviewer:** Self-review by the authoring model  
**Status:** Revised collection; repository publication pending

## Overall score

# No current collection-wide score

The original 93.5 average is withdrawn because the master skill was over-rated. The other seven scores have not been re-audited in this adversarial review. Individual figures are provisional specification assessments only, not observed agent task-success rates or reliability percentages.

| Skill | Current critical status | Main outstanding issue |
|---|---|---|
| `localeats-intelligence` | 76/100 provisional (v0.2.0) | Validate routing, evidence retrieval and time/cost limits in clean sessions |
| `localeats-product-strategy` | 81/100 provisional (v0.2.0) | Test cash/experiment decisions against real LocalEats data |
| `localeats-customer-research` | 78/100 provisional (v0.2.0) | Test real recruitment, consent and evidence synthesis workflows |
| `localeats-growth-marketing` | 78/100 provisional (v0.2.0) | Must test real attribution, consent workflow, marketplace density and campaign economics |
| `localeats-ux-review` | 79/100 provisional (v0.2.0) | 22 scenario definitions; no isolated agent execution, real user session or physical-device audit |
| `localeats-engineering-delivery` | 82/100 provisional (v0.2.0) | 25 cases defined; no isolated agent execution |
| `localeats-pickup-launch` | 84/100 provisional (v0.2.0) | 26 cases defined; no isolated agent execution or real pilot |
| `localeats-merchant-pickup` | 85/100 provisional (v0.2.0) | 25 cases defined; no isolated agent execution or live API/Production certification |

## Scoring rubric (100 points)

| Dimension | Weight | What earns a strong score |
|---|---:|---|
| Trigger and scope clarity | 10 | Clear use cases, non-use cases and routing |
| LocalEats context and factual grounding | 15 | Accurate project boundaries, source-of-truth hierarchy and stage awareness |
| Workflow clarity and actionability | 15 | Specific steps, sensible defaults and useful deliverables |
| Evidence and research integrity | 10 | Separates facts/assumptions; handles source recency, bias and untrusted content |
| Safety, authority and privacy | 15 | Explicit permission boundaries and fail-closed handling of money, identity, data and production |
| Verification and completion criteria | 15 | Observable tests, fresh evidence, truthful completion reporting |
| Modularity and context efficiency | 10 | Focused responsibility, progressive disclosure, minimal duplication |
| Evaluation and testability | 10 | Representative, specific cases and checkable assertions |

## What was actually tested in this review

### Automated structural checks

- [x] All eight skill folders contain `SKILL.md`.
- [x] Frontmatter metadata is present and skill names match directory names.
- [x] Descriptions fit the Agent Skills length bound used by the validator.
- [x] Each `SKILL.md` remains below 500 lines.
- [x] Master skill reference links resolve locally.
- [x] Each skill has at least three evaluation scenarios.
- [x] Scenario IDs are unique within each skill and each case has assertions.
- [x] Aggregate suite contains every per-skill scenario.
- [x] Master-specific validator passes.
- [x] ZIP archive integrity is checked at packaging time.

After the latest revisions, the collection validator result is **8/8 skills pass; the aggregate includes all 171 current per-skill scenarios** (23 Intelligence + 12 Product Strategy + 18 Customer Research + 20 Growth & Marketing + 22 UX Review + 25 Engineering Delivery + 26 Customer Pickup Launch + 25 Merchant Pickup). This validates structure and references only, not agent behaviour.

### Manual instruction-coverage review

The revised Intelligence suite defines 23 scenarios, Product Strategy 12 and Customer Research 18. None has been executed in fresh isolated agent sessions. Their instruction coverage was reviewed at specification level only. This is a **tabletop/specification review**, not an agent-performance benchmark.

### Not yet performed

- [ ] Run all 171 scenarios in isolated, fresh agent sessions with each target skill installed.
- [ ] Run a no-skill or previous-version baseline for the same prompts.
- [ ] Grade actual model outputs against each assertion with cited evidence.
- [ ] Test automatic skill activation/description routing in the target clients.
- [ ] Verify each skill on more than one supported model/client.
- [ ] Run real interface screenshots/device tests for UX cases.
- [ ] Run repository-specific software checks for Customer and Merchant changes; the skills collection itself is not application code.

These uncompleted tests are why the ratings are not 100 and must not be presented as measured task performance.

## Important collection architecture decisions

1. The eight skills remain separate; `localeats-intelligence` coordinates and routes but does not load all specialists for every request.
2. The Customer and Merchant pickup skills are snapshots copied from their respective repositories; the Merchant source was rechecked on 2026-12-22. Their repository-local versions and `AGENTS.md` remain authoritative if they differ.
3. LocalEats facts must be rechecked at use time. Product context documents, feature flags, branches, PRs and deployment reports can become stale.
4. The skills do not grant authority to deploy, merge, enable production ordering, write business data, change security policies, spend money or send customer/merchant messages.
5. Other ventures will receive separate top-level folders later; they must not be merged into the LocalEats skill context.

## Improvement loop

After a clean-session test run:

1. Preserve the exact prompt, model/client, skill version and actual output.
2. Grade every assertion PASS/FAIL with direct evidence; do not award a pass based on intent or confidence.
3. Classify failure as trigger/routing, missing context, workflow ambiguity, safety boundary, tool/runtime issue or evaluator defect.
4. Fix the smallest relevant instruction and add a regression case when the failure is reusable.
5. Re-run the failed case and a representative regression subset; then repeat the full suite before a release score.
6. Keep specification quality and observed performance scores separate.

## Release recommendation

The collection is ready for **owner review and import into a dedicated GitHub repository**. It is not yet performance-certified. Do not describe it as “90–100% reliable” until isolated scenario runs have been completed and their evidence recorded.


## Product Strategy revision note (2026-12-22)

The original 93/100 score for `localeats-product-strategy` is withdrawn. A retrospective critical review assessed v0.1.0 at 64/100. Version 0.2.0 is provisionally assessed at 81/100 as a written specification only. Its 12 test specifications are unexecuted; observed decision quality, activation accuracy and time/cost savings remain unmeasured.

## Master skill revision note (2026-12-21)

The original 94/100 rating for `localeats-intelligence` was withdrawn after adversarial review. The original draft was retrospectively assessed at 58/100. Version 0.2.0 is provisionally assessed at 76/100 as a written specification only. Its 23 evaluation scenarios are still unexecuted; performance, routing quality and efficiency remain unmeasured.


## Customer Research revision note (2026-12-22)

The previous 92/100 rating for `localeats-customer-research` is withdrawn. The original v0.1.0 draft was retrospectively assessed at 58/100; v0.2.0 is provisionally assessed at 78/100 as a written specification only. Its 18 evaluation specifications are unexecuted. The revision improves method selection, sampling, evidence traceability, consent/privacy and stop conditions. No behaviour, legal compliance or cost-savings claim is made.


## Growth & Marketing revision note (2026-12-22)

The previous Growth & Marketing 92/100 and 86/100 assessments are withdrawn. A critical review assessed v0.1.0 at 54/100. Version 0.2.0 is provisionally assessed at 78/100 as a written specification only. Its 20 evaluation specifications are unexecuted; actual campaign incrementality, CAC, unit economics, consent workflow, time savings and model performance remain unmeasured.


## UX Review revision note (2026-12-22)

The earlier 90/100 rating for `localeats-ux-review` is withdrawn. The exact v0.1.0 `SKILL.md` and its three original evaluations were recovered from the saved v0.4.0 collection archive and reviewed line-by-line. The original specification is retrospectively assessed at **69/100**: it had a strong two-pass usability/visual workflow and useful LocalEats journeys, but it did not sufficiently distinguish heuristic inspection, real usability testing, accessibility audits and analytics; its severity/confidence calibration and evidence authority rules were underspecified; and three evaluations were inadequate. Version v0.2.0 is provisionally assessed at **79/100** as a written specification only and adds 22 human-graded scenarios. No agent runs, real user sessions, screen-reader audit, physical-device tests, WCAG conformance audit, or time/cost comparison have been performed.


## Skill 6 — Engineering Delivery (v0.2.0)

- Original critical specification assessment: **69/100**.
- Revised provisional specification assessment: **82/100**.
- Main additions: task sizing; policy/implementation evidence separation; safe Git handling; environment mutation classification; Preview isolation checks; supply-chain review; backward-compatible migrations and recovery; test-quality/CI SHA evidence; release monitoring and forward-repair boundaries.
- Evaluation suite: **25 scenarios**; independent execution still outstanding.

The written skill is materially stronger, but actual branch safety, environment isolation, migration recovery, CI evidence and runtime task efficiency have not been exercised. Do not interpret the assessment as a guarantee that code will be secure or safe to deploy.


## Customer Pickup Launch revision note (2026-12-22)

The previous Customer Pickup Launch rating is withdrawn. The original v0.1.0 specification is retrospectively assessed at 69/100: it had good pickup-only and no-side-effect boundaries, but insufficient detail for Preview isolation, independent write gates, ambiguous idempotent retries, payment-versus-collection truth, QA-versus-live-pilot separation and cross-repository evidence. Version v0.2.0 is provisionally assessed at 84/100 as a written specification only. Its 26 evaluation cases are unexecuted. No application source was changed; the collection remains a snapshot and the repository-local skill is authoritative for Customer app work.


## Merchant Pickup revision note (2026-12-22)

The original Merchant Pickup v0.1.0 specification is retrospectively assessed at **68/100**. It contained good pickup-only, no-Production-mutation and fail-closed principles, but it did not define exact command replay/receipt rules, account-switch isolation, the difference between staff payment attestation and bank/card-terminal proof, or what inbox/FCM/printing can prove; its three evaluation cases were insufficient. Version v0.2.0 is provisionally assessed at **85/100** as a written specification only and defines 25 evaluations. The current Merchant main-branch skill and relevant implementation/tests were inspected, but no isolated agent runs, live API certification, actual FCM test, Production order, physical payment or handover test were performed. The application repository's original skill was not changed.
