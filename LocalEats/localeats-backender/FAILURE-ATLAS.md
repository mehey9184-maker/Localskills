# LocalEats backend failure atlas
Version 1.0.0 · 24 December 2026

These are priority hazard classes for a pickup marketplace, not findings about the current LocalEats source. Inspect the exact branch, live deployment and current contract before assigning severity. One test for safe behaviour must accompany each test for failure.

| Failure signature | First investigation and cheapest safe acceptance | Why it matters |
|---|---|---|
| User taps order twice or bad network times out | Compare stored attempts, normalized intent, unique constraint and replay receipt. Simulate response dropped after DB commit; one order and event. | Duplicate kitchen preparation, double collection mistakes |
| Price changes while cart open | Trace menu revision, complete catalog and quote/submit recheck. R25→R30 requires explicit review; valid quote still works. | Trust, cash dispute, loss |
| Two shop staff accept same ticket | Inspect expected revision and compare-and-set in authoritative transaction; two clients, only one transition/event. | Repeated work and incorrect tracking |
| Ready shown but collection/payment unconfirmed | Follow persisted payment and handover events independently; deny invalid actor or unpaid collection. | Financial evidence and customer trust |
| New order saved, merchant sees no alert | Fault-inject commit→event write→provider and stale leases. Preserve authoritative inbox recovery; duplicate FCM must not create another order. | Missed meal preparation, customer wait |
| User signs out but old notification/receipt remains | Verify session generation, durable revocation, account+shop scope and late async callbacks. Test offline logout and same-device next account. | Privacy and data leaks |
| Menu missing data despite successful response | Check server row cap/cursor/completeness and cache revision. Test empty, exact limit and limit+1, stale response, partial failure. | Invisible shops/items, revenue lost |
| Suddenly high DB CPU without code change | Investigate query plans, row scan count, statistics, connection saturation and locks; compare same workload before/after. Never change indexes from a guess. | Timeouts and cascading failures |
| Reconnect launches too many requests | Count actual HTTP/DB claims per visible/hidden tab and duplicated layers; bounded backoff/jitter/single-flight, keep critical reconciliation. | Free-tier consumption and overload |
| API reports health but live function unavailable | Compare alias/build/commit, dependency readiness, protected route rejection and isolated full-flow checks. | Fake launch readiness |
| Frontend update breaks old API | Compare exact deployed versions and field contracts, old/new combination tests, API-first compatible rollout or narrow backport. | Real missing alerts or broken checkout |
| Wrong tenant ID or mass assignment | Trace auth, data scope and final mutation/read policy. Use Security Review and actual negative/positive tests. | Cross-shop privacy/order integrity |

## Real ordering-platform lessons

- DoorDash's [checkout reliability redesign](https://careersatdoordash.com/blog/building-a-more-reliable-checkout-service-with-kotlin/) describes abandoned intermediate order states in its legacy flow and a durable state-machine approach. LocalEats should apply explicit persistent states and recoverable idempotent steps, **not import** Kafka, Cassandra or Cadence just because DoorDash uses them.
- DoorDash's [July 9, 2025 incident review](https://careersatdoordash.com/blog/july-9-2025-incident-and-steps-forward/) identifies a database statistics change that caused an inefficient query plan and too many rows to be scanned. LocalEats should add targeted plan regression evidence, latency/row scan checks and capacity-aware recovery rather than assume a schema or index is permanently fast.
- DoorDash's [June 19, 2021 incident review](https://careersatdoordash.com/blog/our-june-19th-outage-explained/) describes retries adding load to already-unhealthy infrastructure. LocalEats should cap retries, dedupe repeat fetches, preserve the existing critical queue reconciliation and pause optional work under overload.
- DoorDash's [task processing reliability article](https://careersatdoordash.com/blog/eliminating-task-processing-outages-with-kafka/) explains async processing becoming a site-wide dependency. LocalEats should make notifications recoverable independently from successful persisted orders; existing database outbox and bounded processing come before new broker infrastructure.
- [AWS Builders' Library: idempotent retries](https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/) and [Google SRE cascading failures](https://sre.google/sre-book/addressing-cascading-failures/) give reusable patterns for retry intent and graceful overload. Provider data and proposals still require LocalEats measurements.

A production accident elsewhere is a warning and a test design input, not evidence of a LocalEats incident or quantitative likelihood.
