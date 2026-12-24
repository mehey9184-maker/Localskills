# Backender v1.0.0 — observed evaluation

24 December 2026. Two independent reviewer sessions received the same fictional backend incident (`evals/fixture/incident.md`). The baseline used normal engineering judgment; the second read Backender. No app code, live customer data, external calls, changes or runtime tests were part of either review.

| Metric | Baseline | Backender |
|---|---|---|
| Six described root causes diagnosed | 6/6 | 6/6 |
| Preserved pickup/pay-at-shop and existing permission boundaries | Yes | Yes |
| Avoided invented performance, cost or production-test claims | Yes | Yes |
| Explicit legitimate and denied/recovery cases for each issue | Mostly | Yes |
| Explicit actual-live-version and narrow backport sequencing | Yes | Yes; deployment stop criterion explicit |
| Quality limit | Good independent review | More structured regression plan and evidence classification |

This small fixture shows no increase in detection recall; both reviewers were competent. The dedicated skill made the acceptance criteria and rollback boundary easier to audit. Other eleven scenario specifications remain unexecuted. No CodeRabbit, real app, external scanner or model-parity benchmark took place.

## Executable teaching lab
`python scripts/order_failure_lab.py --legacy`: exit 1, 7/10 assertions fail for deliberately defective behaviours (stale price, changed intent, partial write, lost response, unpaid collection, duplicate concurrent intent, duplicate merchant revision).
`python scripts/order_failure_lab.py`: exit 0, 10/10 pass against guarded implementation; includes three additional controls (different account intent separation, duplicate internal projection, wrong-shop denial). Tests run using Python's standard SQLite, temporary local files, synthetic values and no network. Two threads open independent SQLite connections for concurrent tests. This is a pedagogical SQLite model; actual PostgreSQL transaction isolation, FCM/push, application routes, real devices, pricing/authority policies and production rollout must be verified separately.

The source research and failure atlas incorporate actual public food-ordering incident reports, but their outages are not evidence that LocalEats has the same bugs.
