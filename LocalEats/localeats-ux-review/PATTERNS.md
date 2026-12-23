# LocalEats design system: principles, components, patterns and extensions

A practical companion to [DESIGN.md](DESIGN.md) (visual language). Inspired by the structure of [Uber Base](https://base.uber.com/): principles → visual language → reusable components → interaction patterns → domain extensions. This is a LocalEats playbook, not an import of Uber's branding, assets, product features or code. Source guidance is paraphrased. Some Base sections are transitional, deprecated or not yet available; learn the durable technique, not their implementation details. Do not install a second design library.

## 1. System principles: start with people and outcomes

- **Task first:** define the person, intended outcome and current state. Make the next legitimate action obvious within the first useful viewport. Show critical facts before optional prompts. Avoid asking for a second decision before the first task is complete.
- **Agency and trust:** disclose requirements before commitment; permission requests have a purpose and a recovery path. Optional onboarding/social/install choices are genuinely skippable. Status, pricing, collected/paid and permissions come only from authoritative evidence. Never imply an unsupported capability.
- **Inclusion first:** design for low-cost Android, small displays, large text, reduced motion, slow/offline service, unfamiliar digital payment and diverse South African names/addresses. Preserve keyboard and screen-reader paths. Use visible labels, clear recovery, and familiar language. Do not generalize synthetic testing into actual people’s opinions.
- **Consistency and economy:** find an existing component and state before introducing another. Separate common rules from narrow domain behavior. Prefer existing cached fonts and vector assets, fewer requests, no paid dependencies, no new animations for decoration.
- **Impact over taste:** identify who may be excluded or harmed, compare behavior before/after, and check whether the change improves the real task. Keep production/payment/ownership restrictions intact. See [inclusion principles](https://base.uber.com/6d2425e9f/p/434f39-principles/b/79f8b5) and [accessibility-first process](https://base.uber.com/6d2425e9f/v/56139/p/4462ce-a11y-first-process).

## 2. Design language

Use [DESIGN.md §3B](DESIGN.md#3b-unified-visual-language-deliberate-density-not-cramped-screens-23-dec-2026) as the canonical LocalEats tokens for borders, radii, grid, spacing, height, typography, content, icons, illustration, color, elevation, material, motion and haptics. Do not create a competing scale here. Inspect rendered component metrics with the existing design inspector where permitted, then measure the real app rather than assuming class names produce intended CSS. Adopt only those reference principles compatible with LocalEats brand, usability, accessibility, R0 and supported browsers.

## 3. Component contract

Inventory existing components by name, file, users and states. Prefer a shared primitive, then a narrow composition, then a documented extension. Each touched component must have a role, anatomy, semantic variants, state transitions, accessibility and responsive behavior, usage/non-usage examples and a regression check.

| Component | Contract and intended use |
| --- | --- |
| Button / icon button | One verb-led primary action per decision. Secondary is visually quieter. Minimum 44×44px; icon-only has an accessible action name and an obvious purpose. Ready, pressed, focused, pending, disabled, success and failure states never shift geometry under a tap. |
| Navigation | Global destinations remain distinct and persistent. Preserve selected state, route scroll, forms/cart where appropriate, and relevant badge state. One current destination; a tab badge should explain what awaits the person. On compact screens group additional destinations behind More; on desktop show available tabs when room permits. |
| Segmented control / filters | Use a single-choice segmented group for related views of the same data (Original/Compact, Tracking/History), not a new global destination. Use chips for filters, native radio/checkbox controls when selection semantics demand them, and no color-only selected state. Clear explicitly resets the relevant filter. |
| Text input / select / switch | Stable linked label, useful hint, keyboard-friendly focus, nearby field error and clear validation once relevant. Locked value is read-only, not a fake interactive button. Never silently submit on selection or blur unless the control's established meaning is immediate and authoritative. Switch label describes the thing enabled, with real pending/failure recovery. |
| Card / list / badge | Heading, key facts, truthful status, one principal action, optional details; compare money with aligned values. Make card tappability apparent; nested controls must not activate the wrong item. One meaningful status tag per purpose. |
| Sheet / dialog / dock | Use a sheet for a concise self-contained action or review with context retained, full-screen only for complex flows needing it. Title, explicit close/back, focus containment/return; warn only if closing would lose work. Keep primary action reachable above keyboard/safe areas. |
| Empty / loading | Skeleton with reserved dimensions for first load; genuine empty state explains what is absent and the next sensible action; failed/stale state remains distinct and offers retry. Empty illustration is compact and purposeful; no fabricated counts. |
| Snackbar / banner / notification | Brief result feedback follows an actual action, inline error next to the problem, persistent banner only for a global blocker; actionable order/permission events remain discoverable in the right place. Never obstruct another action or leave misleading persistent unread glow. |
| Progress | Indeterminate activity if total unknown; determinate progress only when backed by measurable work. Show success only after completion has actually been verified; preserve retry/cancel and previous safe state. |

Base references: [navigation](https://base.uber.com/6d2425e9f/p/1413a0-bottom-navigation/b/87cd52), [segmented controls](https://base.uber.com/6d2425e9f/p/05421e-segmented-control/b/46994b), [text fields](https://base.uber.com/6d2425e9f/p/51073e-text-field) (older component guidance, not a request to use deprecated code), [states](https://base.uber.com/6d2425e9f/p/65ae6d), [empty state](https://base.uber.com/6d2425e9f/p/402ac7-empty-state/b/46994b), [snackbar](https://base.uber.com/6d2425e9f/p/72a605-snackbar), [progress](https://base.uber.com/6d2425e9f/p/6799d2-progress-bar).

## 4. Patterns: combine components into complete interactions

Apply the five categories in [Base Patterns](https://base.uber.com/6d2425e9f/n/72580f), adapted to our user journeys. For each pattern write the entry → action → pending → outcome → recovery and re-entry path. Review the entire pattern, not disconnected screenshots.

- **Feedback:** after user action, show immediate local acknowledgement then verified result. Correct status and input errors in context; background event appears in notifications and relevant screen. Dismissing an alert never confirms collection/payment. Avoid success while a request is still pending.
- **Inputting data:** preserve typed values on validation/back/retry, surface the next missing field, use sensible existing defaults; explicit optionality. Existing merchant category choice must appear correctly when editing a saved shop. Ask only for data required at that step.
- **Modality:** route for independent destinations; sheet for short related task; blocking dialog only when decision matters and alternatives are safe; full-screen signup for multi-step account establishment. Respect keyboard/focus and close/back. Keep in-progress cart or menu input.
- **Selection:** category filters, view/sort options and exclusive choices have clear semantics and state. Changing views does not duplicate records, change authority, reset unrelated choices, or trigger unneeded network fetch. More options are disclosed without hiding required primary workflow.
- **States:** first-time/no results/loading/stale/error/closed/outside-radius/disabled/verified success remain distinguishable; test long labels, blocked location, slow network, retry, multiple records, account switch and refresh. If outcome is unverified, label that truth. No ambiguous `Live` claim or fake delivery capability.

## 5. Extensions: reuse foundations in LocalEats-specific workflows

An extension is a specialized combination of shared primitives, **not a separate style system**. Create one only where generic component behavior cannot represent actual domain requirements. Document data owner, state machine, variant, scope, keyboard/phone behavior, failure/retry, evidence and regression; never activate deferred features as a by-product.

- Customer catalog and map: same shop card grammar, real verified location/4 km eligibility, accurate open/closed/browse-only, available menu and truthful price; maps must remain understandable without tiles or location permission, have list alternatives and safe overlay positions. 
- Pickup checkout/Tracking/History: guest browsing → cart → account/consent as needed → authoritative quote → submit once → verified order → merchant Ready → actual merchant-confirmed payment/handover → rating opportunity. Customer Got it means acknowledgement only; track active order until real terminal status. No forced install, ratings or permissions ahead of the core task.
- Merchant kitchen: one order record, A/B presentation only; new → preparing → ready → independently paid and collected, or valid cancel/reject. Oldest/new arrivals, ordinary busy controls and multiple actions fit independently. Preserve elapsed time and business truth, no overlay on a working ticket.
- Merchant menu/configuration: canonical category choices shared across onboarding and editor, explicit save and retry; availability/authority comes from server. Promote WhatsApp/social details only where missing **and needed**, never because a complete phone field happens to have another optional field absent.
- Marketing: printable menu, QR sign and Discover post use real catalog pricing and availability; layout template is a domain extension but shares brand, typography and accessibility. QR destinations/test scan, PDF overflow, no false sponsored/available claims. 
- Other future surfaces (Rider, Admin, AI chat, LocalMarket) consume the shared core only when explicitly in scope. No copying or enabling unsupported Uber verticals.

Learn from [extension playbook](https://base.uber.com/6d2425e9f/p/434226-playbook/b/429556) and [map extension](https://base.uber.com/6d2425e9f/v/0/p/65f6bf-maps): audit before creating, organize reused parts, document ownership and blueprint, validate and maintain. Use source extraction only for public rendered design metrics and own code; no proprietary artwork, private data or external credential collection.

## 6. Apply as a review (required output)

For each relevant layer, state Keep / Fix / Not tested, example source/screen/path and severity. A review is not an approval to deploy. Use a current commit and fresh screenshots where practical; explicitly identify any previously captured evidence or isolated fixture and what it proves. Review both first-time and daily-use states. For each meaningful finding record screenshot or code/stated behavior, task impact, root component/pattern, smallest fix, measurable acceptance. Stop once enough evidence supports the priority; do not rerun unrelated tests. Prioritize blocking task/truth/privacy/accessibility defects, then reusable consistency, then decoration. Produce a short ordered plan for the founder, not a fabricated percentage. If improving code, preserve approved UI identity and require isolated preview/verification before release. Keep intentional visual fingerprints pending review rather than weakening old tests.
