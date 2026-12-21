# localeats-intelligence quality review

## Revision history

- **v0.1.0 initial draft:** original self-rating of 94/100 was withdrawn after independent criticism. The reviewer identified overbroad activation, duplicate/conflicting pickup routing, no concrete investigation budget, disproportionate workflows, weak scoring anchors, incomplete cash discipline and evaluation gaps. A retrospective specification assessment of the original version was **58/100**. This was not a measured model-performance score.
- **v0.2.0 revised draft:** narrows the coordinator's activation scope, makes one-specialist-first routing explicit, establishes repository-local pickup-skill precedence, adds bounded investigation and stop rules, improves commercial cash reasoning, and expands the evaluation set from 12 to 23 scenarios.

## Current assessment

**Provisional specification assessment: 76/100.** This is a critical desk review of the written instructions after revision, not an agent-performance result. The score is deliberately not treated as proof that the skill saves time or money.

Remaining weaknesses: activation description accuracy is not empirically measured; the default file/tool budgets may need calibration on real tasks; specialist handoff behaviour depends on the target agent's skill-loading support; the commercial framework still needs validation against real LocalEats transaction and cost data; and no baseline runs have yet been completed.

## Structural checks completed for v0.2.0

- [x] Master-skill validator passes.
- [x] Collection validator passes: 8/8 skills and 44 aggregate scenarios.
- [x] JSON files parse; master YAML frontmatter parses.
- [x] Local reference paths and skill line limits pass.

## Not yet performed

- [ ] Execute all 23 scenarios in fresh isolated sessions.
- [ ] Run comparable no-skill baselines.
- [ ] Measure correct activation, unnecessary activation and routing errors.
- [ ] Measure investigation actions, elapsed time, token/cost use and unnecessary browsing.
- [ ] Validate commercial calculations against actual LocalEats data.
- [ ] Test across more than one supported client/model.

## Release gate

Do not call v0.2.0 performance-certified or claim that it achieves a 76% success rate. Promote it only after empirical runs demonstrate safe, useful outputs with lower unnecessary work than the baseline and no regression in critical safety cases.
