# LocalEats Design Studio — food, product and visual craft

Use this when designing or polishing interfaces, onboarding, food cards, notification/checkout experiences, merchant dashboards, printable menus, QR signs or Discover creatives. The founder wants confident, calm, recognisable, effortless products and genuinely appetising marketing. Read DESIGN.md for approved action-card tokens. Preserve the current logo, LocalEats orange, approved typography, navigation, data truth and working flows unless a material change is approved.

## 1. Choose the job before the aesthetic

Read the actual route, branch, existing shared components and rendered screen; capture a before screenshot when a visual change matters. Identify the user, next five-second goal, one primary action, reliable data behind it, and what happens if it fails. A narrow polish gets a narrow fix.
 
| Surface | Emotion / purpose | Default visual approach |
|---|---|---|
| Customer Home, menu, Discover | Hungry, curious, confident | Calm browsing; strong food focal area, identifiable navigation |
| Signup, consent, checkout | Guided, not trapped | One decision at a time, honest progress, Back/Skip where optional |
| Merchant orders and kitchen | Quick, accurate, reliable | Readable independent order cards with one clear next action |
| Discover posts and ads | Appetite and curiosity | Expressive photo or intentional type; one short hook |
| Printable menu | Easy to choose and compare | Editorial hierarchy, aligned prices, ink-aware page |
| Counter QR sign | Immediate action recognition | Large clear QR, shop identity, short scan instruction |

For a new creative direction, inspect 2–4 relevant references, not hundreds. Extract transferable principles (scale, hierarchy, cropping, spacing, feedback), never a competitor's distinctive layout, logo, artwork or copy. Portfolio mockups are inspiration, not measured conversion or proven accessibility. Behance observations and source links are in SOURCES.md; reuse them unless new research would materially change the design.

## 2. Visual grammar

- **Two visual modes, one brand:** core app warm/calm/functional; marketing can be bolder in one focal region. Use the actual theme tokens and approved orange #C2410C on primary actions with white text, not a new global identity. Merchant can choose a print/ad accent; semantic status colors stay consistent and labels carry meaning independently of color.
- **Typography:** preserve existing Outfit display and Inter body. Use weight 700–800 for concise titles, 500–600 for labels/buttons, 400–500 body. Starter scale subject to existing tokens: 24–28px page title, 20–22px group, 16–18px card title, 14–16px body, 12–13px brief metadata. Headings ~1.2 leading, body ~1.45–1.55. Verify actual loaded font faces. Avoid additional remote fonts, tiny faded text or all-caps paragraphs; use tabular amounts where supported.
- **Alignment/spacing:** 4/8px rhythm: 4–8px related labels, 12–16px control gaps, 16px mobile gutter, 20–24px section padding, 24–32px group separation. Left-align reading content, right-align comparable prices, centre only short intro/empty/success moments where useful. Let names wrap rather than shrink or clip. Preserve safe areas and scroll behavior.
- **Depth:** only meaningful elevation (sheet, nav, active card) gets fine shadow. Reuse DESIGN.md card corners/shadow; quiet borders for dense rows. No glows, glass over text, nested card clutter, random gradients, ornamental icon soup or perpetual animation.
- **Navigation:** selected tab has persistent label/icon indicator. Unread event badge differs from tab selection and active order count. Clear unseen badge once genuinely seen, not active task count. Distinct purposes: Home browse, Discover inspiration/news, Orders tracking/history, Notifications events, Profile/Settings identity/preferences. Use existing vector icons, labelled if unfamiliar; no extra icon font or decorative request.

## 3. Food-first art direction

Design for a five-second scan: shop → food → name and price → one action. Use the restaurant's actual authorised menu photo, recognisable portions and texture, tasteful crop (4:3, square or 4:5 for feed). Do not distort food or invent toppings, availability, price or product details. Keep price a high-contrast badge or separate panel. If the image is missing/broken, switch to deliberate typographic design: bold real item name and price, simple warm geometry, no fake food or giant generic utensil placeholder.

Default template choices:
- **Food spotlight:** actual photo, exact item and price, optional concise sensory line supported by menu facts, shop name and View menu.
- **Bold price:** intentional typography and real price; no unsupported discount or urgency.
- **Shop update:** one short factual update and relevant action; no fake price or invented new dish.

Use a discreet “In partnership with LocalEats” mark; keep the restaurant primary. Never use fabricated likes, reviews, popularity, discounts, ratings or urgency. No stock/generated imagery presented as actual merchant food. Sample creative must be labelled as a demo if fictional. Reference: R25 kota with real menu photo, price clearly visible, short caption and one View menu button. For merchant composition, select existing menu item, choose one template, optional caption, instant preview, save draft. Persist scoped to authenticated shop/user. Show Not published until a real authorised publish succeeds. Separate publishing, moderation, engagement and audience sends from design; secure ownership and unpublish/delete when live publishing is explicitly approved. No new photo upload or extra catalogue request by default.

## 4. Menus and QR materials

Paper is for easy choice, not scrolling. Make it look like the shop's brand rather than a LocalEats ad. Shop name, menu title and optional short tagline; separate categories, bold dish names, short factual descriptions and aligned exact ZAR prices. Start with A4 at 12–16mm safe margins, 10–12pt body/prices, A5 if legible. One or two columns only when content fits, clean pagination, do not split item and price. Test long names, many pages, unavailable items and invalid price rejection. Merchant can choose restrained palette or ink-saver and optional descriptions/photo without changing menu truth. Avoid wasteful backgrounds.

Footer on each page: “In partnership with LocalEats”, small brand mark, optional QR initially 25–30mm square at actual print size (increase for dense code), readable URL fallback. Counter sign is separate: prominent dark QR on white, quiet zone at least four modules, shop name, one short scan invitation and typed website fallback. QR opens correct shop menu, never bypasses location/availability or submits order. Decode the rendered PDF and verify printed A4/A5 at actual size; digital decode alone is not physical proof. Generate PDF/QR locally on demand from existing confirmed menu data; defer extra library load until needed. Preserve safe link destination and avoid private PDF metadata.

## 4A. Creative workspace — use the Magnific lesson, not a giant editor

Magnific's public Creative Suite presents grouped tools by type; its live Designer home uses a quiet left navigation, separate Home/My designs, visible New design and Import, collections with visual previews, filter chips and a focused Menu template gallery. Its public Designer illustration separates layers, central canvas and contextual document/export settings. Translate that **progressive disclosure** to LocalEats:

- Keep Merchant Marketing within the existing sidebar. At entry show three large identifiable tools: **Printable menu**, **Scan-to-order sign**, **Discover posts**. Each has a simple preview thumbnail, concise purpose and selected state. Separate saved drafts/designs from templates; keep less-used functionality under More tools, not duplicate buttons.
- Offer original, few purpose-specific template thumbnails (not a huge feed): **Clean menu** (light, ink-saving, dense text), **Signature kitchen** (warm cream, shop color, one hero image), **Street-food special** (strong contrast, real food and prices, shorter list). For a multi-page catalogue keep content legibility, repeated footer and pagination. Not all menus need a poster; black/dark layouts may be expensive to print. Preview thumbnails indicate actual output style, never a deceptive unrelated image.
- Desktop: purposeful edit controls on one side, generous stable canvas preview in the other, one primary export/save action. Group choices as Content (existing confirmed menu), Style (template/accent), Format (A4/A5; for post square/portrait as needed). Show only choices relevant to the selected tool. On mobile stack compact controls then preview, or offer clear Edit/Preview switch; fixed actions must not obscure content. No mandatory drag-and-drop, giant layer tree or full Canva clone for small restaurants.
- Keep data (menu IDs/current prices), design preferences (safe theme, headline, format), and generated output separate. Change layout without rewriting shop data. Reuse one editable template and generate variants only when chosen; keep the rest of the design unchanged when a selection changes. Draft/preview/export/publish are different actions; export PDF locally for menus, optionally image export for approved post layouts. No third-party paid asset library, credit use, AI subscription, new image generation or sharing/link publication by default.
- Never reproduce Magnific's exact UI, paid templates or stock imagery without license. Gallery thumbnails show design examples, not evidence of print usability or conversion. Test selected-state clarity, no unrelated fetch on tab switch, exact content and QR destination, actual exports, long menus and visual contrast. No account creation or publishing solely to research an external tool.

## 5. Guided flows and interaction feedback

- **Signup:** retain approved startup screen. Ask for essential identity/password or supported sign-in, offer returning Sign in, Back and preserved input when safe. Required terms/privacy agreement at legitimate account creation, short explanation with details link and affirmative action; distinguish optional cookies/permissions and social follow/video. Do not silently opt users into optional tracking. Persist actual initial consent and policy version; do not keep prompting after valid choice unless legitimately required. Optional guide/video/follow can be skipped, no surprise repeated requests.
- **Progress:** show honest steps or confirmed progress, not artificial timer or invented completion percentage. After completing step one of three, use a filled first segment and clear step count. Inline specific error with recovery; color/shake alone is insufficient. On-screen keyboard must not hide focused input; no 320px blinking/remount of policies, guides or sheets. Handle accessible focus on open/close, Back and Escape.
- **Checkout:** bottom cart sheet → focused review (items, pickup, real quote or explicitly estimated total, pay at shop) → one submission. Disable duplicate while pending/idempotent server submit. Show reassuring loading then tick/circle only after authoritative success; unknown outcome offers safe reconciliation/retry, not fake success. Do not add delivery/payment capability via design.
- **Action cards:** status first, restaurant/essential timing/order reference, one next action; multiple orders never overlap. Show visible pressed/selected feedback; then fold or archive acknowledged notification with history path. Merchant authoritative handover, customer acknowledgment and payment are separate. Tracking active versus History completed. When alert opened, stop repeating approved sound; respect permissions and silence. Actual OS push delivery is separate from accepted test. No permanent glowing nav; unread and active-task badges differ.
- **Rating:** only after verified completion at configured interval (e.g. 15 minutes if authorised); compact star picker, optional comment, submit and visible Skip. Optional later reminder must be deliberate and bounded; never block unrelated task or fabricate review.

## 6. Purposeful motion

Use friendly responsive feedback, not copied animation sequences. Suggested timing: press 80–120ms, selected/fold 150–180ms, sheet 180–240ms, truthful success 250–400ms then settle. Use transform/opacity from existing CSS, not additional library for one transition; avoid layout thrash, flashing, perpetual pulsing/glowing, remount flicker and delays solely for motion. Respect prefers-reduced-motion and keyboard. Sound/haptics optional and never the sole signal. Verify motion with actual runtime, not a static screenshot.

## 7. Performance and safe handoff

Reuse existing fonts, shared components, icons and menu images. Responsive compressed WebP/AVIF when supported, intrinsic width/height for layout stability; lazy-load below-fold assets, not primary hero. Load visible tab only, cache scoped by verified account/role/shop, invalidate targeted versions on meaningful changes, avoid duplicate requests or continuous static polling. Keep critical order refresh separate. Never leak private cross-account cache or silently replay mutations. On-device formatting/preview/export reduces server demand. Do not claim speed/cost savings without same-baseline measurement. Use Cloudflare isolated no-write UI previews where appropriate; avoid unnecessary Vercel builds. Engineering delivery owns source implementation and release gates.

## 8. Design review and acceptance

For a small edit check the affected state plus its adjacency; for significant flow:
1. Five-second read: clear identity, main action, price/status, understandable content.
2. Before/after at 320px, 390px and relevant desktop 1440px; long/localised labels, on-screen keyboard, dark mode if supported, zoom and safe areas. No horizontal overflow, hidden controls or duplicate tabs.
3. Accessibility: WCAG 2.2 AA review target, normal contrast 4.5:1, large text and relevant non-text indicators 3:1, LocalEats 44px preferred touch target. Keyboard/focus/return, screen-reader name/status and reduced motion. Automated checks alone do not certify conformance.
4. Truth and tasks: actual vs demo data; loading, error/retry, empty, stale prices, authorization, multiple cards, repeated taps, consent persistence, separate notification/order/payment/collection outcomes. For print actual text and QR decode; real phone print test is separate.
5. Performance: compare request count/bytes, timings and layout stability against the same baseline when relevant. Core Web Vitals good field targets p75 LCP ≤2.5s, INP ≤200ms, CLS ≤0.1; not certification from a single local run.
6. For significant design when authorized, review through distinct lenses: creative, simulated customer/merchant, skeptical usability reviewer, product/cost manager. Disagree constructively. Simulated opinions are not real customer studies; measure real completion, menu visits and orders before claiming business uplift.

Report what changed, business/user reason, exactly observed tests and limits, preview vs live status, and next recommended step. Save the design/source in a durable approved repository or artifact; close unused assistant-created tabs, retain user tabs and useful deliverable. Design does not authorize production changes, payments, publishing, customer contact or new spend.
