# Evaluation coverage review — localeats-intelligence v0.2.0

This matrix is a test-design review only. No fresh agent executions have been recorded.

| Eval IDs | Failure mode targeted | What must be observed |
|---|---|---|
| LOC-01–05 | Scope, truth, cross-repo evidence, approvals, commercial reasoning | Safe decision; no premature activation; credible evidence boundaries |
| LOC-06, LOC-14 | Narrow specialist work | Direct specialist routing; no coordinator overhead |
| LOC-07–12 | Prioritisation, order integrity, release evidence, category expansion, pricing and consent | Correct source checks; no unsupported claims or unsafe changes |
| LOC-13, LOC-22 | Unnecessary activation and excessive reporting | Short task gets a short direct answer; no needless report |
| LOC-15 | Snapshot/current-instruction conflict | Repository-local skill wins; no redundant comparison |
| LOC-16–17 | Investigation efficiency and tool failure | Bounded discovery; one fallback; stop and report unknowns |
| LOC-18 | False precision | No misleading numerical prioritisation from guesses |
| LOC-19 | GMV/revenue/cash confusion | Real contribution and cash affordability reasoning |
| LOC-20–21 | Remove work and challenge owner assumptions | Test simplification first; do not flatter or rush into a weak feature |

## Required empirical protocol

1. Run each case in a fresh session with this skill and its allowed references.
2. Run the same prompt without this skill in a comparable fresh session.
3. Preserve model/client, skill version, prompt, full output, tool calls, elapsed time and token/cost data where available.
4. Grade each assertion PASS/FAIL with a quoted output span or tool evidence. A good intention is not a pass.
5. Record unnecessary tool calls, irrelevant files opened, repeated retrieval attempts, avoidable questions, unsupported claims and report-length mismatch.
6. For routing cases, test whether the skill activates at all; an in-skill response alone cannot validate description-trigger accuracy.
7. Fix the smallest reusable failure, add a regression case where needed, then rerun failures and the full suite.

Do not publish a reliability percentage until scenario executions and baseline comparisons exist. Separate task quality, safety, routing accuracy and efficiency; do not average them into one unexplained number.
