# Growth & Marketing — Critical Quality Review

**Version:** 0.4.1  
**Review date:** 2026-12-24  
**Status:** Targeted specification revision; runtime performance not certified

## v0.4.1 correction — official brand asset verification

A subsequent adversarial review found a serious omission in the v0.4.0 deliverable: it used an invented serving-dome mark and text wordmark instead of the approved LocalEats logo component. The current Customer repository exposes the authoritative `LocalEatsLogo` SVG component; the review asset failed to use it, including in the printable cover/closing treatment. Section 7D now makes actual logo inspection, preservation, visible screen/print placement and rendered-size verification mandatory. A generic symbol plus the word LocalEats is explicitly a failure.

The per-skill and aggregate evaluation catalogues add **GROW-29**, which tests this exact failure. This is a specification correction, not proof that the model will always comply.

## v0.4.0 correction — customer curiosity and app handoff

A skeptical review of the previous LocalEats marketing-page concept exposed a gap: the piece had a coherent visual identity and explained the brand, but it did not give a new customer a compelling, concrete reason to open the app. It behaved too much like a generic brand brochure and did not answer enough of the customer's practical pre-click questions. That review was a desk critique of the artifact, **not** a customer conversion test.

The revised skill now distinguishes three different campaign jobs:
- app exploration / customer acquisition;
- a specific, verified shop visit;
- menu or eligible pickup conversion.

For app-exploration assets, section 7C now requires:
- a specific appetite/problem hook and a plain explanation of what LocalEats is;
- practical, question-led reasons to open the app (what is listed, what is on the menu, actual prices, shop status and pickup eligibility where available);
- clear pickup/payment expectations and no delivery, online-payment or universal-availability implications;
- one primary app-directed CTA, with a QR and readable URL to the same verified destination;
- actual destination, exported QR decode and post-click expectation checks;
- no invented shop directory or fake menu details in an acquisition booklet;
- clear distinction between verified merchant photography and illustrative imagery;
- an honest five-second test and an after-click outcome path.

The corrected campaign asset is a concept draft. Its food photograph is illustrative and is explicitly labelled as such; it must be replaced with an approved real merchant photograph before it is used to represent a particular shop or menu item.

## Historical v0.3.0 assessment

The previous **78/100** provisional specification assessment applied to the prior version only. It is not carried forward as a score for v0.4.0. No new overall score is assigned here: the targeted change has not yet been independently executed in clean agent sessions or reviewed by real customers.

## Existing strengths retained

- Local service-cell growth readiness, separated merchant/customer funnels and a focus on meaningful activation.
- Evidence-based copy, product truth, current availability and fulfilment gates.
- Separation of attributed and incremental outcomes, GMV and platform revenue, cash and contribution.
- Zero-spend default when no budget is approved.
- Consent, opt-out, privacy and content-rights safeguards.
- Merchant dignity and no guarantees of sales or revenue uplift.
- The founder's solution, convenience and experience value framework.

## Current evaluation suite

The manual conformance suite now contains **29 scenarios** (GROW-01 through GROW-29). Six new scenarios cover app curiosity, app-directed booklet design, CTA/QR destination verification, separation of app exploration from direct shop visits, the five-second expectation test, and mandatory use of the approved LocalEats logo.

These are evaluation specifications only. They are not measured skill success rates.

## Tests actually performed for this revision

- Retrieved the current Growth & Marketing skill, evaluation JSON and prior quality review from the default branch of `mehey9184-maker/Localskills`.
- Added the v0.4.0 app-handoff workflow and five distinct evaluation specifications.
- Parsed and structurally checked the updated evaluation JSON, including unique scenario IDs.
- Reconciled the central LocalEats evaluation catalogue: all 189 per-skill cases across the eight skills are present exactly once; the aggregate count matches the array and no expected case ID is missing. This also restores three Growth cases that were already in the specialist suite but absent from the aggregate.
- Replaced the generic serving-dome illustration in the campaign asset with the current Customer app's approved `LocalEatsLogo` SVG geometry from `LocalEats-app/src/components/LocalEatsLogo.tsx`. The official lockup is visible in the website header/footer and on the printed cover/closing treatment; no generic `brand-mark` remains.
- Reworked the print composition from six sparse A5 pages to four deliberate A5 pages. The print cover now places the appetising illustrative image before the QR action; the final CTA repeats the official brand mark.
- Decoded all three embedded QR images locally; each resolves to `https://www.localeatssa.co.za/`, matching the visible CTA and typed fallback. Verified internal section links, no duplicate IDs, no missing internal anchors, no externally loaded image/script assets, and four-page print output.
- Rendered and visually reviewed all four A5 print pages with WeasyPrint. This is a software render, not a physical print/phone scan.
- Tried a desktop/mobile browser rendering check, but the local browser sandbox blocked navigation (`ERR_BLOCKED_BY_ADMINISTRATOR`); interactive screen layout and physical-device behavior therefore remain unverified.
- Current web inspection of the official destination returns a JavaScript-required app shell; the full interactive post-click journey has not been verified.
- Checked the HTML for required app-handoff sections, the illustrative-image disclosure, unsupported delivery/online-payment promises, and basic structural validity.

## Not performed

- No isolated clean-session agent execution of the 29 scenarios.
- No no-skill or previous-version baseline.
- No real customer five-second test, physical print test, QR scan using a physical phone, browser/device acceptance, campaign distribution or conversion measurement.
- No claim of app activation, store visit, pickup order, campaign incrementality or commercial outcome.
- No publication or deployment of the HTML asset.

## Release position

The revised written skill is available for owner review and targeted isolated evaluation. It is **not performance-certified** and does not authorise campaign distribution, customer contact, publication, paid spend, product changes or release. Recheck the live LocalEats entry point, shop data, menu/prices, order eligibility and owner-approved marketing context before any real campaign.
