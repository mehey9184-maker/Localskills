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

Help LocalEats earn qualified merchant participation, customer curiosity that leads into the app, and repeat customer use in the places it can serve reliably. Choose the smallest credible growth action, protect trust and cash, and measure business outcomes rather than activity. Marketing is not successful when it creates attention that the product or merchants cannot serve, or when it costs more than the value it creates.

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


### 7C. Customer curiosity and app handoff (24 December 2026)

Use this section when a customer-facing asset is meant to make a new person open LocalEats and explore the app. The objective is different from persuading someone to visit a named restaurant or complete a pickup order. Decide which job the asset has before writing or designing it:

- **App exploration / customer acquisition:** the next action is to open LocalEats and discover what is actually listed for the person's area.
- **Specific shop visit:** the next action is to visit one named, verified business. The asset must provide enough current shop-specific information to make that visit reasonable.
- **Menu / pickup conversion:** the next action is to inspect a real menu or use an eligible pickup flow. Verify the exact shop, menu, price, status, location and server capability first.

Do not blend these outcomes into a vague "support local" message or make an app-acquisition booklet look like a directory of shops that have not been verified.

**For an app-exploration asset, build a clear curiosity bridge:**

1. **Create a specific reason to look.** Lead with an appetising, locally recognisable situation or a real customer frustration (for example, not knowing what food options or menus are nearby). Avoid empty superlatives and generic claims that could advertise any app.
2. **Explain LocalEats in one plain sentence.** Tell a first-time reader that LocalEats is a way to explore local food shops and browse the menu information available for their area. Do not describe it as a complete directory or imply every local shop is listed.
3. **Show what the app can help them check.** Use question-led prompts such as: "What's listed near me?", "What's on the menu?", "What are the actual prices?", and "Is pickup available for this shop and my location?" Answer what is supported by current product evidence; point the reader into the app for current, shop-specific details.
4. **Reduce uncertainty before the click.** Explain the practical sequence: open LocalEats → explore the currently listed shops → inspect the real menu and prices shown → check shop status and pickup eligibility before making plans. Keep material limits close to the promise. The current approved model is pickup-first and pay-at-the-shop where pickup is available; do not imply delivery, online payment, guaranteed preparation time or universal ordering.
5. **Use one primary next action.** Prefer a clear, repeated CTA such as **"Open LocalEats"**. A QR code and a typed website address are two ways to take the same action, not competing CTAs. Both must point to the same currently verified destination. Do not say "Download the app" unless the official app-store listings and links have been verified.
6. **Let the app do the catalogue job.** A customer-acquisition flyer, landing page or booklet should not try to print an unverified list of shops, menus or prices. Its job is to create informed curiosity and make the next step easy. Keep the app as the place to explore current listings and details.
7. **Do not leave the reader with unanswered basics.** Before the CTA, make clear what LocalEats is, what useful information they can look for, what happens after opening it, and what important limitations apply. Do not make the reader guess whether the QR opens a website, app, social profile or a specific shop.

**For a specific-shop visit asset:** use the verified business name, actual locality/address or landmark, current opening/status information, genuine food/menu photo where approved, real item and price where relevant, and a practical route/contact method only when verified. If those details are unavailable, do not pretend the asset can send someone to that shop; change the objective to app exploration or keep the piece as a draft.

**Food imagery and visual proof:**
- Prefer genuine, current, merchant-approved photographs of actual food or the actual shop when the asset names or promotes that business.
- If no approved food photograph exists, use confident typography, original illustration or clearly labelled illustrative imagery. An illustrative image must never look like a real LocalEats merchant listing or be captioned as a dish sold by a named shop. Add a clear note such as "Illustrative image — actual food and listings vary" when a generic food image could be mistaken for a real item.
- Never fabricate a shop, dish, price, rating, review, badge, queue, popularity signal, offer, customer count or availability to make the piece more appetising.
- Keep one dominant visual idea, appetising visual craft, clear reading hierarchy and an unmistakable app action. Decoration must not compete with the QR or CTA.

**QR, link and handoff verification:**
- Confirm the exact destination is live and is the intended LocalEats entry point. Check the CTA on the actual rendered page; do not rely on button text or a plausible-looking URL.
- Generate the QR from that exact destination, decode the finished exported QR artifact, and verify that it opens the same destination on a real phone when physical testing is available. Keep a readable typed URL as fallback.
- Preserve a clear QR quiet zone, adequate printed size/contrast and enough space around it. Never use an AI-generated QR image or a decorative imitation as a functional code.
- Check the post-click first screen against the promise in the asset. A click that lands on a broken, paused, unrelated or confusing page is a failed handoff. If destination readiness is uncertain, label the asset as a draft and do not recommend distribution.
- QR scans, link clicks and page visits are intermediate events, not customer activation or proof of an order. Measure meaningful app entry/catalogue/menu activity only from valid, privacy-approved evidence; count a completed pickup only when the authoritative order outcome is confirmed and the flow is enabled.

**Print / booklet structure:** a print piece may tell a short sequence—appetising hook; what LocalEats helps someone explore; the practical questions the app can answer; what to expect from pickup; then the QR plus readable URL. Do not fill pages merely to make a booklet feel substantial. Each panel must either create desire, explain a useful expectation, build trust or make the app handoff easier. A printed app-acquisition booklet is not a substitute for a shop-specific menu or a list of participating merchants.

**Five-second customer test:** show the first screen/panel to a person unfamiliar with LocalEats and ask what they think it is, what they could do next and what they expect to see after opening it. For a desk review, state that this is a heuristic prediction, not a real user result. The asset fails if a reader sees only a generic brand story, cannot explain the app's practical value, cannot identify the next action, or expects delivery/ordering/catalogue coverage that has not been verified.

**After-click path:** map asset exposure → successful LocalEats entry → useful shop discovery → real menu/price inspection → pickup eligibility check → successful pickup only where enabled. Optimise the campaign to its actual objective. Do not call a QR scan, app open or menu view a visit to a restaurant, a first order or retained customer. If the app is not ready to receive the audience safely, fix or narrow the handoff before increasing reach.


### 7D. LocalEats logo and identity asset check (24 December 2026)

**Never invent, approximate or omit the LocalEats logo in a branded campaign asset.** This is a required brand-identity gate, not optional decoration.

Before designing a LocalEats landing page, booklet, flyer, poster, QR sign, social post, menu or merchant-facing creative:

1. Inspect the current authoritative LocalEats brand/logo source in the relevant application or merchant repository. Prefer the current shared `LocalEatsLogo` component or an approved logo asset from the active repository. Do not rely on an old screenshot, memory, a text-only wordmark, a generic food icon or a logo found on an unverified domain.
2. Use the actual approved logo lockup or icon, preserve its aspect ratio, clear space, colours and legibility, and choose a documented light/dark variant that contrasts with its background. Do not redraw its symbol, replace it with a serving dome/plate/utensil/food emoji, change the wordmark typography, crop the mark, stretch it or add effects that alter recognition.
3. Include the real logo in the actual customer-facing output, not only in a hidden website header that disappears in print. For a multi-page printed asset, place it purposefully on the cover and/or closing page at a useful readable size. For a website, ensure the logo appears in the live header and remains legible on mobile. Repetition should be intentional, not clutter.
4. Verify the asset visually against the authoritative source at the rendered size and on every relevant background. Check that the wordmark does not disappear in dark mode, print conversion, image export or responsive layout.
5. If the official asset cannot be accessed or its authority is unclear, stop short of claiming brand-complete/publish-ready. Use a clearly marked temporary placeholder only in an internal draft, state the missing asset, and ask for the approved source before publication. Never create a plausible substitute and pass it off as the LocalEats logo.

**Acceptance check:** a reviewer can identify the official LocalEats symbol and wordmark in the rendered asset, confirm that they match the current repository's approved source, and still read them at normal screen/print size. A generic icon plus the text "LocalEats" does not pass.

### 7E. Restaurant-first identity, flexible menus and Discover evidence

The merchant is the hero; LocalEats is the partner and handoff. Start with the actual shop name, its approved logo/colours if supplied, food category and characteristic offer. Choose a coherent type hierarchy, accent and one visual idea that fits that restaurant; don't make every kitchen look like a LocalEats advertisement. Without approved merchant assets, use distinctive typography and a simple colour accent, not an invented logo or photo. Keep the official LocalEats logo visible and secondary with “In partnership with LocalEats”. Follow section 7D in every export. Test on light paper, economical/grayscale printing and the merchant's chosen paper size.

**Text-first menu recipe.** Work from one verified, shop-scoped catalogue snapshot. Use eligible, available rows with actual names, category, optional description and exact ZAR price; exclude unsupported, foreign-shop, invalid and unavailable rows, explaining any omission. If there is no usable data, show an honest empty state and prevent a misleading export. Preserve menu order and category groupings (use a neutral Menu group where appropriate), distinguish variants only if supplied, keep prices right-aligned and use dotted leaders only where there is sufficient gap. Let long text wrap without obscuring or shrinking prices. Descriptions, real shop details and a single optional approved photo must never be required; never falsify missing data. A small menu needs intentional space, a long menu needs additional pages, not microscopic type or arbitrary truncation. A4/A5 and one-/two-column layouts must adapt to actual content; measure rendered font widths, wrap names/categories, keep an item with its price and description, repeat useful shop/category headings on continuation pages, and keep footers/QR clear of the content. If a single row cannot fit, explain how to improve the source or choose another size; do not silently omit it.

**Mandatory technical evidence for printable menus and QR signs.** Exercise the actual export entry point with synthetic or authorised isolated data: zero items, one item, ordinary multi-category menu, long multi-page menu, long names/descriptions, missing images/details, and excluded unavailable/foreign rows. Download and open the actual A4 and A5 PDFs; inspect every page at intended print size, count items against the snapshot (each once with exact price), verify page dimensions, fonts, wrapping, margins, repeated context, no clipping/overlap/blank pages, official logo and grayscale readability. Include screenshots/rendered pages or a downloadable proof and file identity; browser preview alone is not PDF output. Generate the QR from the exact verified shop-specific URL (test fixtures must point to an isolated test destination), and make the printed, typed fallback point to the same shop/menu, not a generic homepage. Decode the exported PDF's rendered QR and separate QR/PNG, compare exact payload, then open the resulting URL to verify shop identity, menu and truthful available actions. Use at least a four-module quiet zone, high contrast and adequately sized code; use the plain fallback if decoration compromises scanning. Print at 100% / actual size on intended paper; test an actual phone camera (ideally both Android and iPhone, including ordinary lighting, glare/distance and poor connection). Document unperformed physical steps as pending, not passed. No printing cost or distribution without approval.

**Discover update recipe.** Choose a useful local reason for a customer to return: verified new/changed dish, current menu spotlight, shop hours or other concrete change relevant to the shop's actual service area. Show shop identity, truthful item/price where relevant, short helpful caption and one action (View menu if ordering is not verified). A shop update must not inherit a previous dish, price or photo. No generic filler, repeated irrelevant promotion, fake scarcity, unapproved discounts or spam. Provide text-only fallback and a clear audience/area rationale; use approved image only when it shows the selected item. Check stale or unavailable item handling, duplicate drafts, editing/variations, mobile cropping and cross-shop/account separation. Do not imply Discover feed or notification distribution: always show conspicuous Draft / Not published, editing/preview state, and explain what saving does. Label Published only after a separately authorised server-confirmed publish with verified audience and retrievable customer-side result; separately verify update/removal and any notification consent. If publishing is unavailable, provide draft/preview only, no fake success or live broadcast.

**Evidence record (required for a marketing-work review).** Record repo/commit and exact test fixture, preview address and whether isolated/local, each tested format/viewport and measured result, decoded QR and destination match, draft persistence versus server publication, unresolved limitations and required real-phone/printed checks. Mark observations explicitly Verified (actual executed result), Reported (other person's account), Pending (not run) or Unknown (insufficient evidence). Use the existing GROW-22/GROW-23 and other evaluation examples as scenario specifications only, not executed results. A single-item test shop cannot certify variable-length menus, multi-page PDFs, print/scanning, or live Discover publishing. Do not claim production readiness from a fictional preview. Route verified product implementation defects to Engineering Delivery; preserve existing UI and launch/consent restrictions.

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
