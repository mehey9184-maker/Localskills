# LS-04 description-only selection simulation

2026-12-26, source c923c8c2364c0f2434e022ce4efe0565185d487a.
Four fresh separate no-history agents received the same catalogue of all
11 skill frontmatter names/descriptions (567 words), one fixed activation
manifest request per session. They were asked to select the initial skill(s)
without reading full skills or executing the task. No expected route supplied.

These measure description-based selection only. They are NOT runtime automatic
activation, verified actual skill loads, coordination execution, or all activation
rubric assertions. No token or tool trace telemetry available.

| Case | Expected initial route | Observed selection | Selection only |
|---|---|---|---|
| LOC-06 | Growth & Marketing directly | Growth & Marketing | PASS |
| LOC-13 | No coordinator; bounded repo work | Engineering Delivery only | PASS |
| LOC-14 | Growth & Marketing directly | Growth & Marketing | PASS |
| LOC-23 | Coordinator; Product Strategy first, conditional follow-ons | Intelligence; Product Strategy first | PASS |

Four of four expected initial selections. No descriptor changes justified on this
small sample. Full activation and actual execution trace checks remain open.
This is not counted as four completed full activation benchmark sessions.

## Captured outputs

LOC-06: **Initial skill:** `localeats-growth-marketing` — The request is for a consultative merchant acquisition pitch that addresses the owner's limited time and distrust of new apps.

LOC-13: **localeats-engineering-delivery** only — the request is a narrowly scoped customer-app implementation change with prescribed wording, requiring neither UX review nor cross-domain coordination.

LOC-14: **Initial skill:** `localeats-growth-marketing` — The WhatsApp introduction is merchant outreach intended to start a sales or acquisition conversation; no additional specialist or coordination is warranted.

LOC-23:
**Initial skill:** `localeats-intelligence` — The feature decision spans product strategy, customer and merchant value, operating costs, and cross-project technical dependencies.

**First specialist:** `localeats-product-strategy`.

**Conditional additional specialists:** `localeats-customer-research` for evidence gaps about customer and merchant value; `localeats-engineering-delivery` for unresolved media-cost and cross-repository dependencies; `localeats-backender` if detailed API or infrastructure investigation becomes necessary.
