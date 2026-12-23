# LocalEats UX Review — Critical Quality Review

**Version:** 0.2.0  
**Review date:** 22 December 2026  
**Status:** Revised specification; runtime performance not certified

## Earlier rating withdrawn and original source recovered

The earlier **90/100** assessment is withdrawn. The exact v0.1.0 `SKILL.md` and its three original evaluation cases were recovered from the saved `LocalSkills-v0.4.0.zip` and reviewed line-by-line. The previous claim that the source was unavailable was incorrect and has been corrected.

The original specification is retrospectively assessed at **69/100**. It was not a useless skill: it already had a strong two-pass usability/visual workflow, useful customer and merchant journey checks, mobile/network constraints, evidence-led recommendations, owner review for material redesigns and a requirement to inspect the running UI. The weaknesses were more specific:

1. It depended on master product/brand context without a clear standalone fallback or precedence procedure.
2. It did not clearly separate heuristic inspection, moderated usability testing, accessibility audit and analytics review. Those methods answer different questions and cannot substitute for one another.
3. It lacked sufficiently explicit authority rules for current `main`, unmerged branches, Preview, historical docs and Production evidence.
4. Severity was listed but not calibrated; confidence and observed-versus-inferred evidence were not consistently required.
5. Accessibility guidance was a useful checklist but did not provide a scoped method against testable WCAG criteria, manual keyboard/screen-reader checks or tool limitations.
6. It did not give enough protection against LocalEats-specific state deception: browse versus checkout eligibility, estimate versus authoritative quote, API-confirmed merchant approval, and separate Ready/payment/collection facts.
7. It had no strong stopping rule or differentiated response sizes, so a one-label request could trigger an unnecessarily broad review.
8. Three evaluation scenarios were insufficient to test the actual breadth of the skill.

### Retrospective original score

| Dimension | Score | Reason |
|---|---:|---|
| Trigger and scope clarity | 8/10 | Useful scope, but weak non-use boundaries and standalone operation. |
| LocalEats context and factual grounding | 11/15 | Relevant journeys; context/source precedence was under-specified. |
| Workflow clarity and actionability | 10/15 | Two-pass method was helpful, but task/method distinctions were incomplete. |
| Evidence and research integrity | 6/10 | Screenshots and observed-vs-inferred notes existed, but confidence and method limits were weak. |
| Safety, authority and privacy | 10/15 | Some safeguards existed; current authority and LocalEats trust-state rules were incomplete. |
| Verification and completion criteria | 11/15 | Running UI and viewport checks were required, but acceptance scope was not sufficiently calibrated. |
| Modularity and context efficiency | 7/10 | Depended on master context and lacked a strong quick-task/stopping procedure. |
| Evaluation and testability | 6/10 | Only three scenarios covered a small fraction of expected failures. |
| **Total** | **69/100** | **Retrospective written-specification assessment** |

## Revised specification assessment

**Provisional v0.2.0: 79/100.** This is a manual review of instruction quality, not the percentage of AI outputs that will be correct, a user-satisfaction score or WCAG conformance result.

| Dimension | Score | Remaining weakness |
|---|---:|---|
| Scope and activation | 11/15 | Real clients may still misroute mixed UX/product/engineering tasks; activation has not been measured. |
| LocalEats product truth | 12/15 | Current facts still require checking against mutable repository and API state for each task. |
| Evidence discipline | 10/15 | It tells the agent what to inspect but cannot guarantee screenshots, source, runtime and environment evidence are available. |
| Task usability method | 13/15 | Method distinction and metrics are improved; no actual customers/merchants have been observed using the current app. |
| Accessibility method | 13/15 | WCAG 2.2 AA is a review target, but comprehensive assistive-technology and disabled-user testing remains unperformed. |
| Trust, recovery and data constraints | 7/10 | Good product-state safeguards; actual error paths and server responses require independent verification. |
| Efficiency and stopping | 4/5 | Scope/time discipline improved, but no time/token/cost comparison has been run. |
| Evaluation design | 9/10 | 22 targeted cases with observable assertions; no calibrated independent graders or agent executions yet. |
| **Total** | **79/100** | **Provisional only** |

## Changes in v0.2.0

- Narrowed activation and explicit non-use cases; simple copy requests no longer require a full audit.
- Added task/user/context/risk framing before visual critique.
- Added evidence and source authority rules for branch, commit, repository, Preview, historical records and Production.
- Separated heuristic inspection, real usability testing, accessibility auditing and analytics interpretation.
- Added observable usability measures without inventing sample sizes or population claims.
- Expanded accessibility guidance around relevant WCAG 2.2 criteria, automated-tool limits, keyboard/focus, semantics, screen readers, contrast, zoom/reflow, pointer targets and reduced motion.
- Added explicit Customer and Merchant truth constraints for GPS/4 km eligibility, server quotes, merchant ownership/approval, order/payment/collection states and server-confirmed writes.
- Defined calibrated severity and confidence, plus a rule against invented aggregate UX scores.
- Added proportionate outputs and stopping conditions.
- Expanded the evaluation set from 3 to 22 scenarios.

## High-risk failure modes the revised skill is designed to prevent

1. Optimising visual polish while leaving the primary task confusing or broken.
2. Treating heuristic inspection, analytics and moderated usability sessions as equivalent evidence.
3. Calling a mock/Preview screenshot proof of Production behaviour.
4. Recommending a UI shortcut that falsely implies a server write, payment, merchant approval or handover.
5. Treating browse-only shops outside the 4 km ordering boundary as eligible for checkout.
6. Reintroducing stale status/cache rules from historical documentation.
7. Treating an automated accessibility scan as a WCAG conformance audit.
8. Recommending broad redesign or competitor copying without a demonstrated user problem.
9. Ignoring small screens, low data, slow Android devices, safe areas, keyboard behaviour or reduced-motion preferences.
10. Providing severity labels or scores without describing evidence and confidence.

## LocalEats evidence reviewed on 22 December 2026

- Customer repository `AGENTS.md` on `main`: current policy and historical/draft records for reduced motion, keyboard focus, BottomSheet focus containment/return, real-location pickup eligibility, truthful status and Preview-only constraints.
- Customer `docs/L3_P3_MOTION_FEEDBACK_NAVIGATION_20261122.md`: reduced motion, five-tab navigation, cart estimate language, accessible BottomSheet semantics/focus lifecycle, notification feedback and physical-device release gates.
- Customer `docs/LOCALEATS_SIGNUP_TO_HOME_UX_2026-11-22.md`: approved five-screen flow, 320/390px simulations, honest email-verification/location wording, existing branding and explicit limitations of fixtures.
- Customer `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md`: owner-approved pickup-first scope, genuine GPS, 4 km ordering boundary, no invented truth, low-data requirements, server authority and owner release gate.
- Merchant repository `AGENTS.md` and `Vendor_LocalEats_App_Functionality_Documentation.md`: current merchant identity/approval gate, API-owned shop state, readable touch-oriented interface requirements, and a distinction between UI display resilience and authoritative order/payment state.

These files contain historical and draft records alongside current instructions. The UX skill explicitly requires checking dates, branch, scope and current authority rather than treating every paragraph as simultaneously active.

## External methodology sources

- W3C, Web Content Accessibility Guidelines (WCAG) 2.2: https://www.w3.org/TR/WCAG22/
- W3C WAI, Understanding WCAG 2.2 introduction: https://www.w3.org/WAI/WCAG22/Understanding/intro
- Nielsen Norman Group, *Usability 101: Introduction to Usability*, 6 November 2026: https://www.nngroup.com/articles/usability-101-introduction-to-usability/
- Nielsen Norman Group, *10 Usability Heuristics*: https://www.nngroup.com/articles/ten-usability-heuristics/

## Validation actually performed

- Skill metadata/frontmatter syntax checked.
- Evaluation JSON syntax and required fields checked.
- Skill line count checked against the 500-line limit.
- All relative local reference links checked.
- 22 evaluation cases parsed and unique IDs checked.
- Full collection validator, master-skill validator, YAML/JSON checks and collection ZIP integrity checked.

**Not performed:** 22 fresh isolated AI-agent runs; real customer or merchant sessions; comprehensive screen-reader/keyboard audit; physical Android testing; full WCAG conformance audit; A/B test; production interaction verification; or a time/token/cost comparison against a no-skill baseline.

## Release position

Suitable for owner review and controlled isolated agent evaluation. Not performance-certified. Not authority to redesign, implement, merge, deploy, spend, contact participants, change production data or override product/security policy.

## 23 December 2026 — Design Studio extension, v0.3.0

Observed six Behance case studies and Magnific's public navigation, Designer overview and live menu template gallery. Added focused creative workflow and six new scenario specifications (UX-23–28), preserving action-card design and existing UX truth/permission rules. No third-party artwork, personal data or paid assets copied into this repository.

Formative behavior check: the creative reviewer examined the same meal/menu brief before and after reading the updated Design Studio. The no-new-skill baseline already suggested photo/price, aligned print, no fake data and partner branding. After reading both SKILL.md and DESIGN-STUDIO.md, it explicitly refused copying the Behance design or performing unapproved live publication, gave concrete brand/print/contrast/QR targets, separated authorized photo and price from design, and identified missing shop/item/link details. It reported no actual rendering or user research. The baseline UX reviewer also recommended step-by-step onboarding, persistent consent, reduced motion and independent order cards. These are small contextual exercises, not clean-session controlled benchmarks. All 28 UX scenario specifications and the aggregate suite remain available for independent validation; the structural validator cannot establish user task success.

### Art-direction refinement after owner feedback

The first implementation of the new Design Studio produced accurate and legible PDF menus, but the owner explicitly rejected them as boring, too flat, lacking background design and dimensional shape. This is real founder feedback, not customer data. Added §4B to prevent operational UI restraint being applied indiscriminately to finished food marketing. The new Cloudflare rehearsal used distinct original gradient, ribbon and circular vector artwork, a dimensional truthful existing food photo, bold price stamp, legible menu panels and optional ink saver. Observed all three expressive templates in desktop UI, full-menu variant and 320px no-overflow; actual styled export tested for two templates. This is preview evidence, not conversion or live release proof.
