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
