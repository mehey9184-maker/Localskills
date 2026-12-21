# localeats-customer-research — adversarial quality review

## Review outcome

- Original v0.1.0 retrospective specification assessment: **58/100**.
- Revised v0.2.0 provisional specification assessment: **78/100**.
- The previously published 92/100 score is withdrawn. It rewarded the presence of sensible principles without sufficiently checking whether the workflow was complete, efficient or testable.
- These are desk-review scores for written instructions only. They are not observed agent success rates, statistical confidence or evidence that LocalEats research decisions improve.
- None of the 18 evaluation cases has been executed in a fresh isolated agent session.

## Main defects in v0.1.0

1. **Activation and ownership were broad.** Customer research overlapped with Intelligence, Product Strategy, UX Review and Growth & Marketing without a clean boundary or handoff.
2. **The starting point was vague.** “Clarify the decision” was present, but there was no compact research brief defining the unknowns, what evidence could change the decision, existing evidence, thresholds or boundaries.
3. **Method selection was underdeveloped.** Interviews, existing evidence and competitor research were listed, but the skill did not adequately distinguish when to use observation, usability tests, surveys, analytics or behavioural tests.
4. **Recruitment instructions were aspirational.** “Recruit a mix” did not define relevant segments, likely selection bias, lapsed/non-users, digital access, refusal or non-response. It gave no rule against claiming saturation from a narrow sample.
5. **Interview guidance was incomplete.** It advised recent-behaviour questions but did not explicitly separate reported accounts from observed behaviour, test disconfirming explanations or prevent a founder from turning discovery into a sales pitch.
6. **Quantitative analysis was underspecified.** No required denominator, time period, event definition, exclusions, missing-data or sampling caveats meant percentages could be presented without their base.
7. **Synthesis confidence was too simplistic.** Repeated statements were not distinguished from independent corroboration; findings lacked a strict trace from source to quote, interpretation and conclusion.
8. **Consent/privacy treatment was too thin.** It did not clearly separate participation from recording, quotation and promotional reuse, nor cover purpose, sharing, retention, withdrawal, access control and deletion.
9. **No proportionality or stopping rule existed.** Research could expand without a useful decision change, timebox or reason to stop.
10. **Deliverables were too uniform.** The same report expectations risked turning a five-message summary into a full research exercise.
11. **The evaluation set was too small.** Three cases did not test stated-intent bias, source conflicts, privacy, low-literacy inclusion, false thresholds, evidence traceability or whether research should stop.

## Changes in v0.2.0

- Narrowed activation and made specialist ownership/handoffs explicit.
- Added a decision-first brief and a test for whether new research is needed at all.
- Added a method-selection table covering interviews, observation, usability, analytics, surveys, behavioural tests and competitor research.
- Added purposeful recruitment, segment variation, non-user/lapsed-user inclusion, refusal/non-response and saturation cautions.
- Strengthened neutral interview and contextual-observation procedures.
- Added explicit evidence tags and traceability from source to finding.
- Required denominator, time window, event definition and sampling caveats for quantitative claims.
- Improved consent, optional recording, promotional reuse separation, data minimisation, access restriction, retention/deletion and POPIA escalation boundaries.
- Added stop conditions and proportionate output sizes.
- Expanded the evaluation set from 3 to 18 scenarios.

## Provisional rubric — revised v0.2.0

| Dimension | Score | Maximum |
|---|---:|---:|
| Trigger and scope clarity | 8 | 10 |
| LocalEats context and factual grounding | 11 | 15 |
| Workflow clarity and actionability | 12 | 15 |
| Evidence and research integrity | 9 | 10 |
| Safety, authority and privacy | 12 | 15 |
| Verification and decision usefulness | 11 | 15 |
| Modularity and context efficiency | 8 | 10 |
| Evaluation and testability | 7 | 10 |
| **Total** | **78** | **100** |

## Remaining weaknesses

- The revised workflow has not been run against real LocalEats research tasks. We do not know whether the method table and safeguards are practical in short, low-budget field research.
- South African privacy/legal obligations are not interpreted here. POPIA-specific decisions still require the organisation's current privacy/legal adviser; the skill deliberately avoids treating a consent script as legal certification.
- There is no tested standard for translating/interpreting interview notes across languages. The skill now flags this as a limitation, but real examples and participant review are still needed.
- Analytics requirements cannot be verified until event definitions, instrumentation and data quality are inspected in the active product.
- Confidence labels remain qualitative. The skill warns against treating them as probabilities, but evaluators still need a consistent evidence rubric.
- The 18 cases are broader specifications, not a representative sample of every possible research request. Add regressions from actual failures instead of increasing counts for appearance.
- Time, token and monetary savings have not been measured. The skill's proportionality rules are hypotheses until compared with no-skill and previous-version runs.

## Acceptance status

**Ready for the next adversarial specification review, not performance-certified.** Execute all 18 scenarios in clean sessions against both a no-skill baseline and v0.1.0 where available. Record the complete output, skill/model/client version, time/tool use, assertion-level results and remediation. Do not claim better research quality or lower cost until the comparison demonstrates it.
