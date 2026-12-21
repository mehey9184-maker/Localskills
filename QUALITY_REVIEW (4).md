# localeats-product-strategy — adversarial quality review

## Review outcome

- Original v0.1.0 retrospective specification assessment: **64/100**.
- Revised v0.2.0 provisional specification assessment: **81/100**.
- These are critical desk-review scores for the written instructions only. They are not agent success rates, measured reliability or evidence of business outcomes.
- No isolated agent scenario has yet been executed for this skill.

## Main defects in v0.1.0

1. **Discovery was too unconditional.** The skill directed agents to read project context, AGENTS, functionality documents and the canonical register before proposing build work. It did not distinguish an early idea check from a material build decision, encouraging unnecessary repository inspection.
2. **The response template was too heavy.** Six required sections applied to routine questions as well as major decisions.
3. **Experiment fields invited false precision.** The skill asked for a sample, timebox, spend ceiling and thresholds without clearly forbidding invented values when no budget or reliable baseline exists.
4. **Register authority was ambiguous.** "Record the decision" could be misread as permission to edit the canonical register or advance an idea's stage.
5. **Specialist boundaries were insufficiently explicit.** Product strategy overlapped with user-research execution, growth/marketing, UX review, engineering and the master coordinator.
6. **Stopping rules were missing.** The agent was not told when enough evidence had been gathered, or how to proceed when data remained unavailable.
7. **Evidence categories needed sharper separation.** Repository code can establish implemented behaviour but cannot establish demand, willingness to pay or retention.

## Changes in v0.2.0

- Narrowed activation to product decisions; added explicit non-use cases and specialist boundaries.
- Introduced quick idea check versus material decision workflows.
- Made repository inspection conditional on which facts can change the decision.
- Distinguished measured, observed, reported, documented, researched, inferred and assumed evidence.
- Added explicit handling for missing information without paralysis or invented data.
- Added option comparison including do nothing, fix, remove, reuse, experiment and build, with explicit P0–P3 qualitative priority anchors.
- Made experiment budgets, thresholds, sample sizes and timelines evidence/approval-dependent.
- Clarified GMV, revenue earned, cash received, contribution and operating affordability.
- Changed register handling to draft by default; persistent edits and stage changes require explicit authority.
- Added stop conditions and proportional answer formats.
- Expanded evaluation catalogue from 3 to 12 cases, including activation, false precision, owner pressure, spend approval and register mutation.

## Remaining weaknesses

- Current instructions have not been tested in isolated agent sessions; a model may still ignore or inconsistently apply the scope gates.
- The cost/experiment guidance needs calibration against actual LocalEats data and owner-approved budgets.
- Activation wording must be tested in the intended skill runtime; prose cannot guarantee perfect automatic routing.
- Some material product decisions still depend on current Customer and Merchant/API evidence being accessible.
- The 12 cases are useful coverage, not a statistically representative benchmark. Add regressions from actual failures rather than increasing the test count for appearance.

## Acceptance status

**Ready for the next adversarial review stage, not performance-certified.** First run all 12 scenarios in clean sessions against a no-skill baseline. Record model/client, skill version, complete output, assertion-by-assertion result, repository/tool calls and elapsed/token/cost measures where available. Do not claim the skill saves time or improves decisions until that comparison demonstrates it.
