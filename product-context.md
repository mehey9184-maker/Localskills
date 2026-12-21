# LocalEats product and operating context

## Purpose

This file provides shared context to the LocalEats Intelligence skill. It is not a product specification and does not prove current implementation. Recheck the current Customer and Merchant repositories before making decisions or claims.

## Long-term direction

LocalEats is intended to become a broad local food-commerce marketplace, starting in South Africa and expanding only as operations, economics and customer/merchant trust prove repeatable. The intended marketplace may eventually include:

- Restaurants, takeaways and fast-food businesses.
- Township and informal food sellers, including kota shops and street-food vendors.
- Bakeries, cake businesses, cafés and coffee shops.
- Butcheries, grocery and specialist food shops.
- Caterers, food-event businesses and food trucks/mobile vendors.
- Premium and fine-dining businesses and other legitimate food-related merchants.

This is the **marketplace vision**, not a statement that the current app supports every category or has active merchants in each one. Verify actual supported category values, onboarding rules, menu/checkout handling and operational capacity before proposing expansion.

## Current commercial boundary to revalidate

The owner-approved launch materials and repository instructions reviewed in late November 2026 described a pickup-first model:

- Customer discovers a shop, browses its real menu and can use pickup ordering only where the API, shop and launch gates permit it.
- The initial payment arrangement is at the physical shop, using cash or the shop's available physical card machine.
- Current approved marketing context does not authorise claims of delivery, online payment, guaranteed preparation time, automatic discounts, fake customer numbers or platform-operated payment collection.
- A shop outside the 4 km ordering radius may be browsable where the current implementation allows it, but browsing must not imply checkout eligibility. Genuine device location and server eligibility rules must be respected.
- Actual menu prices, shop availability, ownership, order state and payment facts must come from their authoritative API/server path, not marketing copy, stale cache or client assumptions.

**Recheck before use:** the 4 km rule, pickup feature flags, payment terms, fee statements, ordering activation, pilot shop list and deployment state are mutable. Never assume that a previous document's flags or shop counts still describe today.

## Verified repository facts to use as leads

- Merchant repository `.agents/product-marketing.md` (document version v2; last updated 2026-11-22 when inspected) contains owner-approved marketing boundaries, local brand guidance, the verified website `https://www.localeatssa.co.za`, merchant counter-sign requirements and resource limits. Read the current version before marketing work.
- Customer repository `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md` is the canonical long-term idea register. Its lifecycle is `Captured → Research → Cheap experiment → Approved for development → Preview verified → Owner-approved release`, or `Deferred/Rejected`. Ideas do not authorise spend, development, data collection or release by themselves.
- Customer repository `AGENTS.md` and Merchant repository `AGENTS.md` contain safety, repository and release requirements. Read current versions before edits.
- The two repositories contain separate focused pickup skills, which are authoritative for their narrow repository workflows.

These records were inspected from the public repository snapshots during the initial skill design. Their contents may have changed since then.

## Audiences and value propositions

Treat these as discovery hypotheses until supported by interviews, usage evidence and real merchant feedback.

### Customers

Potential value: discover real local food options, see accurate menus and prices, understand whether a shop is available to order from, and place a clear pickup order without surprise fees or false promises.

### Merchants

Potential value: gain discoverability, present an accurate shop/menu, receive manageable pickup orders, control their information and communicate clearly with nearby customers. Merchant value must be tested with the actual types of businesses LocalEats is onboarding; do not assume every vendor has the same devices, connectivity, staffing or digital confidence.

### LocalEats as a business

Potential value: create a repeatable marketplace with trusted supply, returning customers, workable merchant economics and measured acquisition/servicing costs. Growth is not success if it creates order failures, merchant burden, unsustainable subsidies or costs greater than the value generated.

## Business model questions to validate

Before recommending monetisation, establish which side pays, what value they receive, when the fee is triggered, who handles customer support/refunds, what processing and service costs apply, and whether the merchant/customer economics remain viable for small-value food orders. Keep the current no-extra-pickup-platform-fee statement intact unless the owner explicitly changes the business model and all product, contractual and marketing surfaces are reconciled.

Do not assume subscriptions, advertising, delivery commissions, payment revenue, rewards or financing are active. Check the canonical idea register and current owner decisions.

## Brand and experience baseline

The reviewed Merchant marketing context specifies the existing LocalEats identity, coral/charcoal palette and friendly, short, concrete English. Preserve the actual repository's established logo, navigation, components, typography and layout unless a verified usability problem or explicit owner-approved redesign calls for change. Do not invent brand assets or overwrite a real uploaded shop/menu photo with generic stock content.

## Research and confidence

Use first-party evidence first: owner-approved documents, current code, actual API contracts, user/merchant interviews, support incidents and observed product behaviour. Use public web research when competitor facts, current prices, regulations, technology limits or market conditions may have changed. Label each claim as observed, documented, researched, inferred or assumed. Include dates and citations for external facts.
