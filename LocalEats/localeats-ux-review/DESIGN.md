# LocalEats action-card design system
## 1. Visual atmosphere
Founder direction (22 December 2026): Google Stitch-inspired finish and iPhone-like reliability, while preserving LocalEats identity. Warm, calm daily-use interfaces (density 5/10, variance 3/10, motion 3/10). An actionable card should explain the situation and make the next step obvious. Prefer the smallest repair over a screen redesign.

## 2. Palette and roles
- Canvas: Slate 50 `#f8fafc`; dark Slate 950 `#020617`.
- Raised surface: `#ffffff` / Slate 900 `#0f172a`.
- Ink: Slate 900 `#0f172a`; secondary Slate 700 `#334155`.
- Whisper boundary: Slate 200 `#e2e8f0`; dark Slate 700 `#334155`.
- Brand action: existing approved burnt orange `#c2410c`, white label; use one primary action in a card.
- Orange 50/100 for a required location action. Amber for actionable uncertainty, not generic decoration. Emerald 100 with dark emerald text for acknowledged/saved feedback. Status hues communicate facts, not promotional pressure.
- No bright gradient glow or new external imagery. Keep the existing logo, typography, shop cards and navigation.

## 3. Typography and spacing
Preserve LocalEats’ existing Outfit display and Inter body pairing: Outfit 700 at 16px for action-card titles; Inter 500 at 14px for clear descriptions; Inter 600 at 14px for buttons. Reserve 12px for short secondary metadata. Use relaxed 1.4–1.5 leading. Host approved open-license variable WOFF2 families from the app origin; keep the core Latin fonts cached, load other Unicode subsets only when needed, preserve license notices, and verify the actual font faces loaded in preview rather than accidentally judging system fallbacks. No additional remote font or image request just for polish. Long names and translations wrap rather than disappear. Spacing: 12–16px inset and 8px gaps; consistent 12px controls, 16–20px card corners; icons subordinate to content.

## 3A. Alignment, glanceable copy and boundary discipline

Founder direction (23 December 2026): a customer or merchant should understand a screen at a glance. Use a content-first layout, not arbitrary alignment or a larger font everywhere. This project standard applies to daily operational screens and cards, not just visual mockups.

**Place by role, not decoration.** Use stable leading/trailing grid edges across neighbouring cards; left-align headings, object names, labels, descriptions, and long values in the current left-to-right interface. Right-align comparable money, counts, dates or trailing controls on consistent columns; a short status can sit at the trailing edge when it remains legible. Center only standalone icons, intentional welcome/empty or success compositions, and button contents. Keep icon and text baselines aligned; use consistent 8/12/16/24px spacing roles, not improvised margins. Label above value on narrow screens where columns would collide; preserve semantic reading/focus order when stacking. Never force a whole row to fit by shrinking the type.

**Give every element one job.** Within an operational card, assign these slots in order: (1) object or situation heading; (2) one meaningful status; (3) only the facts necessary for the decision; (4) one primary action and optional secondary action; (5) Details when genuinely useful. No repeated heading/description/status, marketing filler, decorative badges or unexplained technical terms. The header should have a short name, not a paragraph. Prefer 2–5 words for headings, 1–3 words for action labels, 2–4 words for badges, and one short plain-language sentence for help when needed. These are editing targets, not hard truncation: preserve consent, prices, location eligibility, collection/payment distinctions and recovery steps. Reveal additional non-critical information on demand; never hide critical costs, blockers or required choices behind a tap. Use sentence case, meaningful verbs, correct accessible names and familiar South African English. Do not use ambiguity to reduce word count.

**Typography.** Short secondary labels use the existing Inter at 12px/500–600 with sufficient contrast; body 14px/500 and clear leading; approved headings retain Outfit. Use 600 for action and label emphasis, not all text. Prefer stable cached existing font faces. Use tabular numerals for financial totals where supported. Contrast and hierarchy must not depend on colour alone.

**Protect the boundary.** Use responsive grid/flex with min-width:0 on shrinkable text columns, max-width:100% on children, gap and padding inside the card, and wrap or stack before collision. Break long unbroken data safely. Preserve meaningful text, full accessible names and actions; ellipsis is acceptable only for non-critical identifiers with an accessible full-value path. Avoid fixed text heights, absolute text positioning, overflowing pills, overlapping controls, offscreen primary buttons, hidden horizontal scrollbars used to disguise a layout defect, and global overflow clipping as a workaround. Keep 44px touch targets. Reserve image, status and async content space so a loaded font, changing count, loading indicator or notification does not move the action while the user taps. Press feedback is immediate and local; respect reduced motion. Never animate text across its container boundary or delay interaction for a fade.

**Concrete copy and placement examples (not claims of new live functionality):**
- One shared location guidance card: heading “Location needed”; one line “Check your location to find nearby pickup shops.”; action “Check location”. Shop card: truthful “Browse only” and a distance state only if helpful; no duplicate paragraph. Keep outside-range/closed/unavailable distinctions and any eligibility-critical information.
- Pickup: leading restaurant name and order reference, trailing actual total; separate “Ready for pickup” and “Unpaid · Pay at shop”; action “Got it”, short help “Hides the reminder, not the order.” History still explains collection has not been confirmed. Never label acknowledgement as collection.
- Merchant order: leading order identifier/customer-safe summary, trailing time and total; status on own line, action “Accept order” / “Mark ready” only when authoritative state permits; expanded details for items when useful. Several simultaneous orders remain independently operable.
- Notification: concise event heading, one essential fact, time on the trailing edge if it fits; only an actionable notification gets an action. Reading clears unread treatment according to real state rather than leaving a glow.

**Acceptance checks for each touched flow:** capture normal, long name/unbroken value, loading-to-loaded, pressed, error and completed states at 320px, 390px and desktop; test larger text/zoom, reduced motion and keyboard/touch. Inspect DOM bounding rectangles against card content edges; no text or icon intersects unrelated content or an action, no unexpected horizontal page scroll, all critical content remains readable, no tap target shifts during load or feedback, no truncation of payment/status/price/error recovery. Confirm alignment with shared grid (leading text, comparable trailing values, intentional centered elements), inspect actual fonts/weight and contrast, read each card at a glance. Compare against the previous rendered version. A mock or checklist alone is not a tested application result.

References for principles (adapted, not copied): [UX Writing Skill](https://github.com/content-designer/ux-writing-skill), [IBM Carbon content guidance](https://www.carbondesignsystem.com/building-blocks/foundations/content), [IBM Carbon button guidance](https://www.carbondesignsystem.com/building-blocks/core/components/button/guidelines). Use these with existing LocalEats requirements; no new runtime dependencies or paid services.

## 4. Component behavior
- Required: neutral instruction + specific next step; primary filled orange. Optional: subdued outlined action plus a clearly tappable dismissal. Recoverable error: explain the precise problem, then Retry. Use actual permissions/data to choose states.
- Buttons: minimum 44×44 CSS px, semantic buttons, visible keyboard focus. Brief pressed scale 0.98, only transform/opacity or colour transitions; never a permanently bouncing or pulsing control.
- Card: diffused shadow `0 1px 2px rgba(15,23,42,.04),0 6px 18px rgba(15,23,42,.035)` where elevation helps; use borders where dense. No stacked content, fixed overlays on buttons, or heavy raster texture.
- Acknowledgement: immediately confirm the selected action; smoothly transition to a compact row or history as appropriate. Preserve any still-active order, separate notification acknowledgement from payment/collection, keep a visible details path. Only authoritative operations may claim a server save.
- Permission recovery: distinguish denied/unavailable/timeout from out-of-range. Never spoof GPS or imply availability before confirmation.
- Loading and empty: distinguish loading, last verified state, error and truly empty; use stable skeletons instead of invented counts.

## 5. Responsive and motion
Mobile-first single column; test 320 and 390px, desktop, long labels, reduced motion, keyboard focus and dark-mode contrast. Allow text and action rows to wrap; never let a scroll column shrink an order card or clip its actions. Avoid layout thrash, continuous animations and unnecessary API requests. Subtle entry/fold feedback: 150–180ms ease-out on opacity/transform; disabled when reduced motion is requested. Avoid dropping keyboard focus during collapse.

## 6. Verification and rollout
Preview exact components with synthetic data and no live API, on Cloudflare for UI/UX. Test success, failed permission, multiple independent orders and reopening. Consolidate approved changes into one production release per app; do not activate new order/payment flags or claim physical Android/Windows acceptance from an emulator. Keep screenshot and regression evidence, no fake analytics, no blanket “100%” claims.
