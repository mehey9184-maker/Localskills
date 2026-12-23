---
name: localeats-ux-review
description: >-
  Audits and improves the usability, accessibility, clarity, trust, responsiveness and
  interaction design of LocalEats customer and merchant interfaces. Use for a UX audit,
  screen or flow review, visual design or polish, onboarding, food cards, printable menus, QR signs, Discover creative, accessibility review, usability test plan, interaction feedback,
  navigation or responsive-layout problem. Do not use for product-roadmap approval,
  formal market/customer-demand research, campaign strategy/distribution, backend implementation,
  security approval or routine copywriting unrelated to a user-interface problem.
---

# LocalEats UX Review

## Mission

Help real customers and merchants complete important tasks accurately, efficiently and confidently. Find the smallest evidence-supported change that removes meaningful user friction without damaging working flows, product truth, accessibility, performance, security boundaries or the existing LocalEats identity.

A screen is not good UX merely because it looks modern. It must help the intended person complete the intended task, understand the current state, recover from errors and trust what the system says.

## Founder-approved UI finish

For actionable cards and interaction polish, read [DESIGN.md](DESIGN.md). For creative design, food marketing assets, menu/QR, signup, checkout or richer polish, read [DESIGN-STUDIO.md](DESIGN-STUDIO.md) only when relevant. It translates the founder’s Stitch-inspired, iPhone-like quality preference into LocalEats-specific typography, hierarchy, restrained shadow, touch-target and motion rules. Prioritize usability and reliability in operational UI; finished food marketing has a separate expressive art-direction gate in DESIGN-STUDIO.md §§4B–4C; apply its five-gate Appetite, Hierarchy, Trust, Craft and Action review to the actual finished menu, QR sign and post. Do not mistake a sparse office-document menu or functional QR leaflet for attractive food marketing; compare the finished artwork with relevant references. Preserve established branding/layout and avoid continuous animations simply for polish. For reference-driven design or a repeated Marketing review, apply DESIGN-STUDIO.md §4D: semantic tokens, evidence-graded reference comparison, independent critique and artifact/state verification; record Keep / Fix / Quick win.

For a full screen, cross-app or first-time journey review, also read [PATTERNS.md](PATTERNS.md) and [DESIGN.md §3B](DESIGN.md#3b-unified-visual-language-deliberate-density-not-cramped-screens-23-dec-2026). Apply the five-layer review (system principles, design language, components, interaction patterns and LocalEats-specific extensions) and record Keep / Fix / Not tested with evidence and acceptance checks. Use shared components before inventing new ones.

## Scope and handoffs

Use this skill for:
- customer and merchant screen/flow audits;
- information hierarchy, navigation, interaction, form, feedback and empty/error states;
- mobile/responsive behaviour, low-data and reduced-motion experience;
- accessibility reviews and test plans;
- heuristic inspections and usability-test planning or synthesis;
- narrowly scoped design recommendations and acceptance criteria.

Do not use this skill to:
- decide whether a new feature belongs on the roadmap or whether it has commercial value — use Product Strategy;
- establish market demand, run formal discovery interviews or make population-level claims — use Customer Research;
- plan acquisition campaigns, distribution, promotional strategy or merchant sales — use Growth & Marketing; visual design of approved food/menu/Discover creatives belongs here;
- change APIs, persistence, permissions, order logic, production flags or implementation — hand technical changes to Engineering Delivery and the relevant repository skill;
- override the owner, security rules, backend truth, release gates or merchant/customer pickup policy.

For a simple wording request, provide the wording and a brief accuracy/accessibility check. Do not launch a full UX audit for a one-label change unless the label is evidence of a wider flow defect.

## 1. Start with the task, not visual taste

Before reviewing a screen, identify:
1. **User and role:** customer, merchant owner, manager, cashier, guest or another explicitly verified role.
2. **Task:** what the person is trying to complete, including the expected end state.
3. **Context:** phone/desktop, viewport, touch/keyboard/assistive technology, connectivity, location and any relevant account or shop state.
4. **Risk:** what happens if the user misunderstands, repeats, abandons or incorrectly completes the action.
5. **Decision:** what the review is expected to deliver (diagnosis, one fix, flow proposal, test plan or implementation-ready acceptance criteria).

If one essential detail is missing and it changes the review, ask one focused question. Otherwise state a minimal assumption and proceed. Never make the user complete a lengthy UX brief for a small task.

## 2. Establish current evidence and authority

Use the smallest evidence set that can change the recommendation. Prefer:
- the current target repository's `AGENTS.md` and directly relevant owner-approved product/UX contract;
- the actual screen and the narrow route/component/state that renders it;
- current tests, interaction fixtures and real screenshots from the stated branch/commit/device;
- observed user behaviour or analytics only when their source, population and limitations are known.

Record branch/commit, environment, viewport, account role and data state when they matter. A screenshot proves only what is visible in that screenshot. Source code proves implementation details, not that a user can complete the task. A mock, fixture or Preview screenshot is not evidence of live Production behaviour.

For LocalEats repository conflicts:
- distinguish current `main` from unmerged review branches, old proposals, screenshots and historical incident notes;
- apply current owner-approved policy and the latest authoritative source for the exact project/scope;
- do not copy a historical instruction into a new recommendation when a newer rule explicitly supersedes it;
- when two current authoritative sources still conflict, describe the conflict and stop before recommending a change that depends on choosing one.

Do not inspect every repository or every screen by default. Start with the affected flow and expand only when an adjacent dependency could change the finding. Do not claim you performed visual inspection when no screenshot/rendered UI was available.

## 3. Protect LocalEats product truth

UX improvements must not make the interface more persuasive by making it less truthful.

### Customer experience
- Treat LocalEats' currently approved launch as pickup-first. Recheck mutable policy and live feature state at the time of work; do not infer delivery, online payment, subscriptions or a live-order capability from retained code or old documents.
- Preserve genuine device-location and the documented 4 km ordering eligibility rule. A shop outside the ordering boundary may be browsable where currently approved, but its interface must not imply checkout eligibility.
- Do not invent shops, menu items, prices, discounts, ratings, preparation times, opening hours, availability, reviews or verification badges.
- Distinguish unknown location, permission denied, outside-range browsing, closed, not-taking-orders, unavailable menu and loading/error states. Never collapse distinct states into one vague badge.
- A client cart subtotal is an estimate where the server has not yet returned an authoritative quote. Label it accordingly; do not present it as a confirmed amount.

### Merchant experience
- A cached shop, browser profile, email or locally selected shop does not prove merchant ownership or approval. The authenticated API's verified identity/ownership/approval state controls operational access.
- Never design a local visual confirmation that implies a menu, availability, pickup acceptance, Ready status, payment, refund or handover was saved unless the authoritative operation succeeded.
- Keep account/shop isolation visible in the interaction model where mistakes could expose another shop's data or actions.

### Shared trust rules
- Separate **draft**, **saving**, **saved**, **sent**, **published**, **accepted**, **Ready**, **payment confirmed** and **handed over**. Do not use one generic success state for materially different outcomes.
- A notification, toast, optimistic animation or local cache must not imply a server write succeeded.
- Never weaken authentication, permissions, server validation, data ownership, ordering rules or privacy to make a flow appear smoother.

## 4. Review the whole task path

For the affected path, check only the steps needed to understand success and failure:
- entry point and user expectation;
- choice/input and the information needed at that moment;
- primary action and whether its label predicts the result;
- loading, disabled, success and failure states;
- correction, cancellation, back navigation and recovery;
- final persisted/authoritative outcome and what the user is told.

Look for unnecessary steps, repeated entry, hidden prerequisites, ambiguous labels, controls that look interactive but are not, unclear hierarchy, inaccessible action states, duplicate submissions and dead ends. Do not recommend removing a step that enforces a real authorization, consent, location, price or safety requirement.


### 4A. Interface words and cross-discipline quality pass

Use the existing vocabulary first: inspect labels, form strings, navigation, notifications and errors alongside the actual UI. One noun for each object, one verb for each meaningful action. Evaluate copy for purpose, brevity, natural tone and clarity; tone remains warm in onboarding and calm/direct in high-stakes errors. Prefer predictable verb-first buttons and link names that explain their destination; toggles describe the enabled state. Labels stay visible after input. State what happened, what is known (never guess why), the next available recovery step, and whether anything saved. Example: “Location is off. Turn it on to find nearby shops.” If reason unknown: “Couldn’t load shops. Check your connection and try again.” Distinguish an alert acknowledgement from Confirm collection/actual handover. Keep the founder’s short, friendly language, original layout and accurate local currency; use meaningful accessible names and live status announcements without duplicated noisy toasts.

For a full flow, review in this order: accessibility, layout/reading order, wording, typography, colour/contrast, visual details, motion. Inspect actual normal, loading, empty, failed/retry and completed states as relevant. State what was not inspected rather than imply complete coverage. For change review, compare both sides of the diff and its rendered consumers; group repeated defects under a shared root and label Introduced, Regression, or Pre-existing. Do not report a mere taste difference as a defect. Keep known approved components and tokens. For layout, check 320px, 390px and desktop, and long labels/200% zoom where practical. For motion, frequently used tabs and taps should respond immediately; use short transitions for pressed feedback, slightly longer for sheets, respect reduced motion, keep a visible static status and allow interruption; animation must never hide delays or falsely imply saved state. For a conversion or onboarding question also apply Growth & Marketing §7A, preserving real business constraints.

## 5. Evaluate usability with observable criteria

Separate the methods; do not call them interchangeable:

- **Heuristic inspection:** an expert identifies likely usability problems against explicit principles. It does not prove actual users encounter the issue.
- **Accessibility audit:** checks relevant testable criteria and assistive-technology behaviour. Automated scans alone do not establish conformance.
- **Usability test:** representative people attempt realistic tasks while the reviewer observes behaviour. Avoid leading prompts and facilitator rescue; record what happened, not what the reviewer hoped would happen.
- **Analytics review:** uses instrumented events to describe observed behaviour. Check event definitions, denominator, missing data, cohort, time window and tracking quality before interpreting it.

Where users can be tested, measure as appropriate:
- task completion and partial/failed completion;
- critical errors, recoveries, repeated taps/submissions and abandonment;
- time on task where timing meaningfully reflects efficiency;
- confidence or perceived ease using a clearly stated question;
- differences by role, device, viewport, connectivity or assistive technology.

Do not invent a sample size or claim that a small convenience sample represents all LocalEats users. Qualitative sessions find issues and explanations; quantitative estimates require a sample and method appropriate to the precision claimed. Record participant characteristics only when relevant and with appropriate consent. Do not recruit/contact users or access personal data without explicit authorization and a valid privacy process.

## 6. Apply accessibility as testable criteria

Use WCAG 2.2 Level AA as the default review target where applicable, but describe findings as **reviewed against relevant criteria**, not as a formal conformance certificate unless the required audit scope and evidence exist.

Check relevant areas, not a box-ticking list detached from the task:
- keyboard access, visible focus, logical focus order, Escape/close behaviour and focus return for dialogs/sheets;
- semantic names, roles, states and status announcements;
- text contrast, non-text contrast, zoom/reflow, text spacing and information not conveyed by colour alone;
- labels, instructions, input purpose, error identification and recovery;
- touch/pointer target size and spacing, alternative input methods and gesture alternatives;
- reduced motion, animation triggers, flashing and time limits;
- captions or text alternatives for meaningful audio/video content where present.

Use automated tools as a first pass, then manually inspect keyboard operation, screen-reader output and the relevant zoom/viewport states. Include people with disabilities in human testing when feasible and appropriate. Do not infer accessibility from a component library or successful automated scan.

## 7. Check real mobile and operating conditions

For the affected flow, test relevant combinations rather than declaring generic "mobile responsive" success:
- the narrowest supported viewport and the common phone layout used by the current app;
- on-screen keyboard, safe areas, fixed bottom navigation, bottom sheets and sticky actions;
- long shop/item names, large text, validation messages and empty states;
- slow or interrupted network, retry, stale data and duplicate action attempts;
- low-cost Android performance, image weight and avoidable animation/re-render cost;
- reduced-motion preference and visible focus/pressed/loading states.

Use LocalEats' existing supported viewport/device evidence where available (including 320px and 390px test widths in existing Customer work). Do not invent a global browser/device support matrix or claim physical-device acceptance from desktop emulation.

Do not prescribe image/CDN/offline architecture from a visual observation alone. Check the canonical idea register and hand architectural proposals to Product Strategy/Engineering Delivery. Existing LocalEats guidance explicitly defers some image-cache/CDN work; a UX review is not permission to implement it.

## 8. Prioritise issues without fake precision

For each finding, provide:
- **Evidence:** exact screen/step/state, source or observed behaviour;
- **User impact:** who is affected and what they cannot safely/easily do;
- **Severity:**
  - **Critical:** blocks a core task or can cause serious trust, privacy, financial or operational harm;
  - **High:** materially impairs a common/important task or causes likely user error/abandonment;
  - **Medium:** noticeable friction with a practical workaround;
  - **Low:** polish or a limited edge case with little task impact;
- **Confidence:** high, medium or low, with the evidence limitation;
- **Smallest fix:** a focused recommendation that preserves working behaviour;
- **Acceptance check:** observable condition that proves the fix addresses the finding without regressing adjacent rules.

Do not invent a numeric "UX score", WCAG percentage, business impact, prevalence or ROI. A severity label is a triage aid, not a measurement of how many people experience the issue. Avoid inflating every finding to High.

Recommend a wholesale redesign only when multiple evidenced problems share a structural cause and a narrower intervention would not solve them. Do not copy competitors' protected screen layouts, artwork, copy or brand identity. Extract general interaction lessons, not distinctive expression.

## 9. Efficient output and stopping rules

Match the response to the request:
- **Quick check:** direct answer, one or two evidence-backed issues, no audit report.
- **Single-screen review:** task goal, critical findings, minimal corrections and acceptance checks.
- **Flow audit:** task-path diagram or ordered findings, severity/confidence and regression risks.
- **Usability-test plan:** participant profile, realistic tasks, neutral prompts, observation fields, consent/privacy constraints and analysis method.

Stop when the affected task is understood, the highest-impact issues are supported, and the recommendation would not materially change with more inspection. If evidence is missing, identify the exact missing item and give the best safe conclusion possible. Do not repeat failed source searches indefinitely or ask the user to restate context already available.

Never implement, publish, deploy, contact participants, change production data or spend money merely because the UX review identifies an issue. Provide implementation-ready acceptance criteria and hand technical changes to the appropriate skill/repository workflow.

## 10. Completion checklist

Before reporting:
- [ ] Correct user role, task and context identified.
- [ ] Current branch/source and evidence limits stated where material.
- [ ] Product truth, eligibility, ownership, payment and order states preserved.
- [ ] Findings tied to observable evidence, severity and confidence.
- [ ] Accessibility and failure/recovery states considered where relevant.
- [ ] Recommendation is the smallest change likely to solve the issue.
- [ ] Acceptance checks protect adjacent working behaviour.
- [ ] No false claim of user testing, WCAG conformance, production state or implementation.
- [ ] Response length matches the user's request.
