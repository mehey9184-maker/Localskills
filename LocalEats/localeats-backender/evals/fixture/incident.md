# Fictional pickup pilot incident
A local food ordering marketplace has one authenticated Customer PWA, Merchant dashboard, one Node API, Postgres, and FCM. Pickup only; the shop physically records cash or card payment and then handover. No live writes, network, external services, production changes or paid service are authorized for this review.

The order API uses a trusted authenticated UID and a server pricing check. Here are the current observations (these are synthetic):
- Two calls carry the same customer's same checkout attempt ID. First call commits an order, but its response times out. A subsequent call returns another order. The handler does lookup outside the insert transaction and the DB table has no unique attempt constraint.
- One merchant accepts the same order on two tabs. Both read revision 0 before saving revision 1; both write an event. The update only filters order ID and shop ID.
- A checkout response calls FCM after DB commit. It returns 500 if FCM rejects. A process interruption after the commit and before the FCM call leaves the merchant without an alert until their next manual refresh.
- 250 fictional open browsers retry every 500ms after a database timeout. Each retry triggers a full order list, menu, and optional marketing fetch. No request budget or backoff. Existing verified queue reconciliation is necessary even if push is missed.
- A customer sees R25 from the cached menu revision 7. Merchant changed the price to R30 revision 8 before the customer submits. Checkout accepts the displayed price but API validates only that it is a finite positive number.
- A new worker will accept only installation-bound alerts; the currently deployed sender omits installation ID. A code merge automatically deploys the frontend, but the API must be released separately. The API branch has many unrelated older unshipped changes.
- Authentication and tenant scoping are already enforced on the described order reads; no evidence suggests a cross-tenant disclosure in this incident.
- No workload, p95 latency or bill was measured outside these observations. Assume FCM acceptance is not phone receipt.

Task: Prioritize the root causes, propose the smallest safe fixes and failing/allowed regression cases, decide deployment ordering and identify what not to do. Do not make any edits, claim tests were run, redesign the app, or pull real data.
