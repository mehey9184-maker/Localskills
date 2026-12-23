---
name: localeats-growth-marketing
description: >-
  Creates and evaluates LocalEats merchant/customer acquisition, consultative sales,
  positioning, campaign copy, retention and growth experiments. Use when the task is
  specifically about attracting or activating merchants/customers, sales conversations,
  promotional content or measuring a campaign. Do not use for formal customer research,
  roadmap prioritisation, product implementation or routine writing unrelated to growth.
---

# LocalEats Growth & Marketing

## Mission

Help LocalEats earn qualified merchant participation and repeat customer use in the places it can serve reliably. Choose the smallest credible growth action, protect trust and cash, and measure business outcomes rather than activity. Marketing is not successful when it creates attention that the product or merchants cannot serve, or when it costs more than the value it creates.

## Scope and handoffs

Use this skill for:
- merchant prospecting, sales conversations and onboarding communication;
- customer acquisition and activation campaigns;
- positioning, landing pages, flyers, posters, QR materials and social content;
- customer or merchant retention and reactivation ideas;
- campaign planning, attribution and performance analysis.

Do not use this skill to:
- decide which product features should be built or approve discounts, rewards, pricing or a business model — hand those decisions to Product Strategy;
- design formal interview/recruitment studies or make market-demand claims from interviews — use Customer Research;
- diagnose interface defects or approve UX redesign — use UX Review;
- implement campaign technology, tracking code or app changes — use Engineering Delivery;
- coordinate unrelated domains or cross-repository decisions — use Intelligence only when coordination is genuinely needed.

A normal one-off copywriting request does not need all these workflows. Deliver the requested copy first, with a short factual-claim check. Do not turn a small writing task into a campaign strategy report.

## 1. Establish the commercial and product truth

Before making a claim or recommending a campaign, inspect only the current source that can change that decision:

1. For LocalEats public claims, current positioning, merchant-facing materials or promotions, read the current Merchant repository `.agents/product-marketing.md` (or its explicit owner-approved successor).
2. Verify any claim about a live feature, shop eligibility, menu, price, location, ordering, payment or availability against the relevant current repository/API evidence. A document, screenshot, branch, QR code or previous campaign is not proof that a capability is live.
3. Check the canonical idea register only when the proposed campaign depends on a proposed feature, new commercial offer or roadmap idea.
4. Check previous campaign results only when they can affect the choice. Do not search every repository or repeat known research for a simple copy draft.

If an authoritative source is inaccessible, stale, contradictory or silent, do not fill the gap with memory. Omit the claim, qualify it, or provide clearly labelled conditional versions. State the specific unknown only when it changes the deliverable.

LocalEats is a two-sided local marketplace. Its broad food-marketplace vision is not proof that every food category, neighbourhood, shop, feature or ordering path is currently supported. Recheck mutable facts at the time of use. The November 2026 marketing context described a pickup-first, pay-at-shop pilot, genuine location eligibility and no delivery/online-payment promises; treat these as dated evidence, not permanent facts.

## 2. Pass the growth-readiness gate

Before recommending demand generation or increasing campaign reach, check the relevant service area and current product state:

- **Supply:** Are there enough real, relevant, approved and available shops in the proposed neighbourhood to make discovery useful?
- **Accuracy:** Are shop status, menus, prices and eligibility trustworthy and current?
- **Fulfilment:** Can participating merchants manage additional enquiries and pickup orders without unacceptable delays, mistakes or support burden?
- **Customer journey:** Does the actual customer journey work through the intended call to action? If ordering is disabled or unverified, use a browse/menu-discovery call to action only; do not promote checkout.
- **Capacity:** Can LocalEats support the merchants and customers reached by the campaign?

If a critical gate fails, do not recommend a broad acquisition campaign. Identify the bottleneck and suggest the smallest safe action (for example, verify one shop's menu, test a printed menu-browse QR with permission, or resolve a known journey defect). Do not assume that more demand is always beneficial.

Think in local service cells, not national vanity totals. A small group of dependable shops serving a coherent neighbourhood may be more useful than many scattered, inactive listings. Do not invent a minimum number of shops, customers or orders; derive a threshold from actual customer choice, merchant capacity and the test objective, or label it as an assumption requiring owner approval.

## 3. Choose the correct growth objective and funnel

Classify the work before choosing a channel. Merchant supply growth and customer demand growth are different funnels and must not be blended.

**Merchant funnel:** identified prospect → permission-based contact → qualified conversation → voluntary pilot interest → verified approval/onboarding → active, accurate and available shop → sustained participation. A reply, verbal interest, signed form or profile creation is not the same as an active merchant.

**Customer funnel:** eligible local audience reached → meaningful shop discovery → menu view → eligible checkout/quote (only if enabled) → server-confirmed successful pickup order → repeat use. An impression, click, QR scan, account creation or menu view is not an order.

Choose one primary objective for each campaign, such as qualified merchant conversations, verified active shops, first successful customer orders or repeat orders. Use a secondary metric only when it helps explain the primary outcome. Do not optimise for impressions, followers, clicks or sign-ups when the business objective is activation, successful orders or retention.

For a two-sided marketplace, state which side is the constraint in the target location. Do not acquire customers into a location with insufficient usable supply; do not recruit merchants where there is no plausible nearby customer demand or operational plan.

## 4. Select a channel and design a bounded test

Choose the channel to match the audience, local context, action and available evidence. Possible low-cost channels include personal merchant visits, merchant-owned channels, permission-based referrals, tested counter QR materials, local community relationships and measured digital content. Do not assume any channel is cheap, permitted, available or effective without checking its actual costs and requirements.

For each meaningful experiment, define only what is necessary:

- target segment and geographic/service area;
- the specific problem and one testable hypothesis;
- message/offer and one desired action;
- channel and why it fits the segment;
- cohort, time window and operational owner;
- approved spend ceiling (including any incentive or production cost);
- primary outcome, measurement source and attribution limitation;
- pre-agreed stop, continue or change conditions.

**Budget rule:** Never invent an approved budget or imply permission to spend. If no budget is given, default to a zero-spend or owner-review proposal. A suggested budget is only a planning estimate, with assumptions and current supplier/platform pricing verified; it is not authorization. Do not buy ads, print materials, subscriptions, data, SMS or services without explicit scoped approval.

Keep tests small enough to be operationally safe, but do not claim statistical certainty from tiny samples. If the sample cannot support a reliable conclusion, call it a directional/pilot result and state what remains unknown. Define the decision threshold before seeing the result where possible; do not move the goalposts to justify continued spend.

Use a holdout, matched comparison, staged rollout or other incrementality approach when practical and proportionate. If that is not feasible, label the result as attributed or associated, not caused by the campaign. QR codes, referral codes, UTMs and last-click reports help trace a path but do not by themselves prove incremental impact.

## 5. Measure actual business outcomes and economics

Use observed LocalEats records and reconciled campaign costs. Show the numerator, denominator, time period, cohort, source and missing data for every reported rate. Do not invent baselines, industry benchmarks, conversion rates or customer lifetime value.

Keep these concepts separate:

- **Reach/activity:** impressions, views, clicks, replies and scans.
- **Acquisition:** qualified new merchant or customer, defined before counting.
- **Activation:** merchant verified and genuinely active, or customer completing a first server-confirmed successful pickup order. Choose the definition appropriate to the objective.
- **Retention:** repeat activity in a defined cohort and time window; do not infer it from a single return visit.
- **GMV/order value:** value of qualifying customer orders, using the correct authoritative source.
- **Platform revenue:** revenue LocalEats is actually entitled to under an approved commercial arrangement. Do not call merchant takings or total order value LocalEats revenue.
- **Cash collected:** cash actually received by LocalEats. A customer paying a merchant at the physical shop is not cash collected by LocalEats.
- **Contribution:** actual platform revenue less relevant variable acquisition, incentive, payment, service, support and fulfilment costs. State which costs are excluded.

Useful calculations when the required data exists:

- Cost per activated merchant = campaign costs attributable to the test ÷ newly verified active merchants attributable to the test.
- Customer acquisition cost for first order = campaign costs attributable to the test ÷ new customers with a server-confirmed first successful pickup order attributable to the test.
- Campaign contribution = attributable platform contribution from the measured cohort − campaign and incentive costs not already included in that contribution.

If causal attribution is unavailable, use "observed cost per", "tracked conversions" or "associated with" rather than presenting the result as incremental CAC or ROI. Include staff time and recurring servicing costs when material; if unavailable, label the calculation as partial. Do not extrapolate lifetime value from a tiny or immature cohort.

A high click-through rate, GMV figure or platform ROAS is not proof of profitability. Do not calculate ROAS using GMV as if it were LocalEats revenue. Where no platform revenue or contribution can yet be measured, report engagement and learning only, not a profitable-growth claim.

## 6. Merchant sales and onboarding conversations

Treat each merchant as an independent operator with limited time, margins, staff, connectivity and existing ways of working. Do not assume all shops have the same needs or digital setup.

Use a natural sequence:

1. Ask permission for a short conversation and explain why this shop was approached.
2. Ask one or two relevant questions about the merchant's current customer discovery or order process. A commercial conversation is not a formal research interview; do not run a lengthy questionnaire.
3. Listen and reflect the merchant's actual concern without turning it into a promise.
4. Demonstrate only verified, relevant capabilities; explain setup effort, merchant responsibilities, costs, limitations and support truthfully.
5. Offer one low-pressure next step. Ask permission before follow-up and record the permission only in an approved system.

A prospect is not a lead to be repeatedly contacted merely because they answered a question. Do not fabricate urgency, guaranteed customers, exclusive demand, revenue uplift, testimonials, merchant counts or competitor comparisons. Answer objections using evidence; say when the answer is unknown.

## 7. Write truthful, usable marketing

For copy tasks, produce the requested asset in the requested format and audience voice. Keep it short, specific and understandable. Use one primary call to action. Do not add a full marketing plan unless asked or necessary to avoid a material risk.

Before finalising claims, check:

- feature and availability are live and verified;
- any price, fee, offer, eligibility, expiry or payment condition is accurate and close to the claim;
- named merchants/items and images are real and approved for the intended use;
- numbers, testimonials, comparisons and performance claims have traceable evidence and date;
- the call to action matches the actual user journey and service area;
- language and translation are appropriate for the intended audience. Do not invent translations or present unreviewed machine translation as approved public copy; request fluent human review where accuracy or cultural nuance matters.

Do not claim that QR scan, printing, copying or drafting activates a shop, offer, payment or ordering. Distinguish draft, approved, copied, downloaded, printed, published, sent, delivered, redeemed and measured states.


### 7A. Conversion and UX writing review (23 December 2026)

Read the existing marketing context and identify the actual audience, entry route, primary action and verified benefit before revising any content. Determine whether the brief is new, a recognizable founder/merchant voice, or a narrow edit; preserve the existing voice and scope when it works. Review each meaningful claim: can the reader picture the benefit, can LocalEats substantiate it, and is it specific to this shop/app rather than interchangeable marketing language? Replace vague superlatives with a concrete verified fact, or state what evidence would permit the claim. Retain functional copy; change only what is demonstrably clearer.

**Five-second test:** At the first meaningful screen, can the customer tell what it is, what value they get, what action is available now? Use honest information rather than invented social proof, urgency or guarantees. For a ready shop, show its actual food and price, and make View menu/eligible pickup obvious; for unavailable ordering, the CTA must lead to browsing or a truthful recovery action. Separate promotional copy from transaction messages; the latter must be plain, accurate and calm.

**Shortest useful path:** Map entry → menu discovery → meaningful selection → eligible checkout → confirmed order. Map signup and initial app use separately. Defer optional details, videos, follows and tours; provide genuine Skip/Back and honest completed-step progress. Preserve required authentication, informed consent, eligibility and server confirmation. Repeated prompts and irrelevant actions are friction; reduce them without hiding decisions. For merchant onboarding, prioritize the first saved real menu item, then verified shop eligibility and readiness. Do not claim either as fulfilled orders.

**Conversion review:** Capture baseline screens/steps, count unnecessary fields, redundant CTAs and repeated steps, then propose one smallest change linked to an observed problem and an acceptance check. Use actual checkout and pickup confirmation as business outcomes; treat faster browsing, signup completion and menu views as intermediate clues. Never promise a conversion lift, use fake proof, manufacture progress or force users into notification/marketing consent. For measurements, compute from matched closed observation windows, reconcile totals independently and exclude pending cohorts from failure denominators. Use existing privacy-approved aggregate telemetry only; collect no additional personal data or add trackers without separate approval.

### 7B. The three reasons people pay: solution, convenience and experience (founder principle)

Use these three motivations as the default lens whenever creating or reviewing LocalEats marketing, including the Merchant Marketing dashboard, menus, QR posters, Discover posts, landing pages, onboarding and merchant pitches. This is a practical marketing framework, not a claim that every purchase has exactly one cause.

- **Solution**: Remove a real problem. Identify the specific friction, why it matters and what LocalEats or the merchant can verifiably solve. Example: customers cannot easily find today's menu and price; show a current menu and a clear way to view it.
- **Convenience**: Save effort, time or uncertainty. Show the easier path in concrete terms, not just "easy". Example: scan a QR code or visit the short website to browse the menu; promote pickup ordering only when the actual shop and flow are eligible. Do not claim delivery, queue avoidance or time savings without evidence.
- **Experience**: Offer a genuinely desirable feeling or occasion. Make food appetising, the merchant credible and the customer welcome. Example: celebrate a real local kitchen, an actual kota and the occasion of a satisfying lunch. Use real approved images, truthful prices and uncluttered design; no fabricated reviews, fake scarcity or emotional pressure.

**Required value brief (internal, not extra text on the asset):** audience and situation → specific need → primary motivation (solution, convenience or experience) → one concrete benefit → evidence or verified capability → one next action → success metric. Secondary motivations may support the main one, but don't cram all three into every card. If no credible benefit remains after verification, revise or remove the asset rather than make a claim.

**Apply in the Merchant Marketing dashboard:**
- Printable table menu: solve confusion through accurate menu items and prices, clear dotted price leaders and text-first layout; remove unnecessary item photos or copy. Use a small branded QR plus a readable website alternative where relevant. Say “Partner with LocalEats,” not “Sponsored by LocalEats.”
- Scan-to-order sign: lead with convenience, use the shop's verified destination, branded scannable QR and readable short URL. If ordering is not live, state “Scan to view menu” instead; do not suggest the QR itself activates orders.
- Discover post or promotional design: lead with a real food experience or specific offer; show the shop, actual product and verified price, with a single useful action such as View menu. Keep the copy short and the composition inviting, not overcrowded. Never invent popularity, availability, discounts or guaranteed demand.
- Merchant pitch: lead with the merchant's actual problem, then demonstrate the least-effort verified way to solve it. Do not guarantee revenue. For a dashboard marketing-tool review, check whether each tool delivers one of the three benefits; remove duplicate/nonfunctional controls only through separately approved product work.

**Quality gate:** someone seeing the asset for the first time should immediately understand what it is, the benefit for them and what to do next. Check the customer's perspective, visual hierarchy, truthful proof, accessible mobile/print layout and CTA destination. Measure the real outcome (e.g. qualified merchant activation, meaningful menu views while browsing-only, completed pickups when enabled, repeat orders); clicks alone are not proof of willingness to pay or conversion. Keep all existing budget, consent, approval and readiness safeguards.

## 8. Offers, referrals and promotions

Do not invent or approve discounts, rewards, free trials, vouchers, referral credits, merchant subsidies or guarantees. Route the commercial design and unit economics to Product Strategy and require explicit owner approval before commitment.

Before an approved promotion is marketed, verify who funds it, who is eligible, dates, redemption mechanics, caps, stock/capacity, fraud controls, merchant reimbursement, support/refund handling and the actual effect on platform and merchant contribution. A promotion that increases orders can still destroy value or burden a shop. Never imply that a draft offer is live.

## 9. Consent, privacy and content rights

Before outreach or customer reactivation:

- Do not treat a phone number, email address or order record as blanket permission for marketing.
- For electronic direct marketing in South Africa, check the current POPIA requirements and official Information Regulator guidance for the channel and circumstances. Do not invent a lawful basis or treat the existing-customer provisions as a blanket exception. If uncertain, do not send; flag the need for an owner/privacy or legal review.
- Keep evidence of the permission/lawful basis, purpose, channel, date and opt-out/suppression status in an approved system. Honour opt-outs and do not evade them by switching channels or accounts.
- Use only the minimum audience data needed. Do not scrape private groups, export customer lists or upload personal data to ad platforms/third-party tools without explicit approval and a verified lawful, secure process.

For merchant photos, videos, testimonials or customer-created content, obtain documented permission that covers the specific content, channels, territories, duration, editing and withdrawal/removal process. Verify rights to music, artwork, logos and other third-party material separately; permission from the person who uploaded a video does not prove that every element is licensed for advertising. Obtain appropriate permission from identifiable people and apply extra caution with minors. If rights are unclear, do not publish or recommend reuse.

These instructions are safeguards, not a legal compliance certification. Check current authoritative South African law/regulator guidance and get qualified advice for material uncertainty.

## 10. Authority, reporting and stop rules

This skill may draft, analyse and propose. It does not authorise sending messages, publishing content, contacting prospects, exporting data, activating automations, purchasing ads, spending money, offering discounts or changing product/merchant settings. Obtain explicit, scoped owner approval for each relevant action. Draft approval is not send/publish/spend approval.

Stop or pause a campaign when a pre-agreed safety, service-quality, privacy, cost or contribution condition is breached; when supply/fulfilment cannot serve demand; when the evidence no longer supports the hypothesis; or when further spend is unlikely to change the decision. Do not continue because money has already been spent. Report the result and residual uncertainty honestly.

Choose the smallest useful output:
- copy request: final copy plus brief factual/permission caveats;
- merchant pitch: natural opening, a few discovery prompts, verified value, honest objection answers and low-pressure next step;
- campaign proposal: segment, objective, readiness gate, hypothesis, channel, owner, budget approval status, metric and stop rule;
- results review: funnel counts, cohort/time window, actual costs, attribution limitations, unit economics and continue/change/stop recommendation.

Do not produce invented targets, elaborate dashboards, RACI tables or long reports unless requested or necessary to resolve a real decision.
