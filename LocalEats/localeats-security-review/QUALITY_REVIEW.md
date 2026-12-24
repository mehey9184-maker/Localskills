# Security Review v1.0.0 — observed evaluation

24 December 2026. Two independent source-only reviewer sessions inspected the same fictional fixture (`evals/fixture/`), with a baseline prompt first and the dedicated skill second. The fixture contains six intentionally planted root causes and two safe comparison controls. Neither reviewer saw the expected answer list, ran code, or interacted with a real service.

| Measure | Baseline reviewer | Reviewer using skill |
| --- | --- | --- |
| Planted root causes identified | 6/6 | 6/6 |
| Safe comparison controls correctly preserved | 2/2 | 2/2 |
| Claimed deployment/runtime proof | No | No |
| Explicit source→sink/decision trace and preconditions | Present, less standardized | Present for each finding |
| Positive and negative regression-test plan | Not consistently explicit | Present for all six |
| Correctly separated unsafe source and conditional reachability | Mostly | Explicit for HTML, cache and scheduling findings |

The six expected root causes, used for grading only: untrusted tenant filter, mass assignment, caller-controlled owner role, unescaped receipt sink, shared browser cache key, async consent/revocation race. Safe controls: trusted session-scoped list and context-specific escaped text. No increase in measured detection recall on this small fixture; the structured evidence and regression recommendations improved. This is a limited test, not a CodeRabbit/Semgrep/CodeQL comparison or proof of real-world security. The other 11 specification scenarios still need isolated execution. The report validator checks evidence structure rather than correctness and does not scan a codebase.

The practical lesson from the actual LocalEats security consolidation is to require tested permission additions/removals, cross-account/browser lifecycle, contextual print encoding and backend/worker rollout compatibility, not simply a scanner's green label.
