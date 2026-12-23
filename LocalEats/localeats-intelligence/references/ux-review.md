# LocalEats UX Review specialist

Use `../localeats-ux-review/SKILL.md` for dedicated customer/merchant UX work. The specialist separates task usability, heuristic inspection, user testing, accessibility review and analytics evidence; it does not claim these methods prove one another.

## Routing boundaries

- Route screen, flow, visual design or polish, food cards, print menus, QR signs, Discover creative, responsive, interaction, accessibility or usability review to `localeats-ux-review`.
- Route roadmap value, feature approval, pricing or business-model decisions to Product Strategy.
- Route formal interviews, sample design or customer-demand claims to Customer Research.
- Route campaigns, merchant pitches or acquisition copy to Growth & Marketing.
- Route APIs, persistence, permissions, order state, implementation or release work to Engineering Delivery and the current repository-local specialist.

Do not invoke the UX specialist for a simple copy request unless the wording reveals a wider interface or trust problem. For a narrow request, inspect only the affected screen and dependencies that could change the answer.

## Non-negotiable LocalEats truth constraints

Preserve current owner-approved pickup scope, genuine GPS and the 4 km order-eligibility boundary. Browsing outside the boundary must not imply checkout eligibility. Do not invent shop, menu, price, availability, opening-hour, rating, preparation-time, payment or order facts. A client estimate is not an authoritative server quote. Merchant ownership and operational approval come from the authenticated API, not local cache or signup completion. Distinguish order acceptance, Ready, payment confirmation and physical handover. A local toast, optimistic animation or cached state cannot prove a server write.

## Evidence and change boundaries

Check the current target repository, branch, commit, actual running UI and relevant test evidence. Treat historical docs, mockups, unmerged branches and Preview screenshots as limited evidence, not proof of current Production behaviour. If authoritative sources conflict, report the conflict instead of choosing silently.

Prefer the smallest evidence-supported repair. Preserve LocalEats identity and working flows. Material changes to navigation, brand or established interaction patterns require owner review before implementation. A UX finding is not authority to change APIs, business rules, production data, release flags, spend or customer/merchant contact.
