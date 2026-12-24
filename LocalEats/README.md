# LocalEats Skills

Ten independently invocable skills for LocalEats. Collection revision: 1.1.0. Security Review and Backender have focused independent fixture exercises; the full clean-session evaluation suite remains outstanding. They share product context and safety principles but have distinct responsibilities.

| Skill | Role | Use it for |
|---|---|---|
| `localeats-intelligence` | Master coordinator | Cross-functional work, task framing, routing and final accountability |
| `localeats-product-strategy` | Product/business strategy | Roadmaps, priorities, opportunity evaluation, pricing and business models |
| `localeats-customer-research` | Research | Interviews, feedback, customer language, demand and competitor evidence |
| `localeats-growth-marketing` | Growth and sales | Merchant pitches, acquisition, copy, campaigns and retention experiments |
| `localeats-ux-review` | UX and design | Usability, visual design, food/print/Discover creative, accessibility and responsive journeys |
| `localeats-engineering-delivery` | Software delivery | Root-cause debugging, architecture, security implementation, tests and release readiness |
| `localeats-security-review` | Security reviewer | Evidence-led vulnerability scans and triage |
| `localeats-backender` | Backend reliability | Authority, order/data consistency, queries, caching, retries, outbox, incident and release sequencing; safe code simplification |
| `localeats-pickup-launch` | Customer pickup specialist | Customer discovery, menu, cart, read-only quote, safe submission, API/merchant handoff and pilot-readiness gates |
| `localeats-merchant-pickup` | Merchant pickup specialist | Merchant ownership, menu, orders, payment-at-shop, handover and dashboard readiness |

## How the skills work together

- Start with `localeats-intelligence` for a broad LocalEats request. It establishes the actual project state and selects the smallest relevant specialist.
- Invoke a focused specialist directly for narrow work.
- Do not load all ten skills for every task. Use progressive disclosure and only the relevant specialist.
- For Customer pickup changes, use the current repository-local `SKILL.md`, root `AGENTS.md` and current functionality documentation as authoritative. For API/Merchant changes, use the current `LocalEats-Dashboard.2` instructions and nested API source. Use collection copies as review artifacts/fallbacks, not as automatic replacements for repository-local instructions.
- The master and specialist skills do not grant production, financial, messaging or release authority. Register edits and idea-stage changes require explicit owner instruction.

## Actual project references

- Customer repository: `mehey9184-maker/LocalEats-app`
- Merchant Dashboard/API: `mehey9184-maker/LocalEats-Dashboard.2`
- Canonical idea register: `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md` in the Customer repository
- Merchant product-marketing constraints: `.agents/product-marketing.md` in the Merchant Dashboard repository

All paths and facts must be rechecked against the active branch and current implementation before use.

## Dedicated security review

Invoke `localeats-security-review` for evidence-led scans, vulnerability triage, and regression verification. Use Engineering Delivery for approved repairs and releases. The new skill has a fictional source-only exercise; no CodeRabbit parity claim.
