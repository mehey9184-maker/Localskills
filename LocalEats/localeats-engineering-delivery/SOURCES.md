# Engineering Delivery — Sources and project provenance

Reviewed on **22 December 2026**. External standards inform method only; they do not certify LocalEats. Owner instructions and current repository policy control LocalEats scope and permissions.

## External engineering/security references

- DORA, *Software delivery performance metrics*: current five measures are change lead time, deployment frequency, failed deployment recovery time, change fail rate and deployment rework rate. Use them as contextual improvement signals, not vanity targets or required reporting for every task. https://dora.dev/guides/dora-metrics/
- OWASP, *Application Security Verification Standard 5.0.0*: a structured source of security verification requirements for web applications and services; apply the relevant controls proportionately and do not claim full ASVS verification from a narrow code review. https://asvs.owasp.org/
- GitHub Docs, *Secure use reference*: prefer workflow dependency lockfiles where supported; otherwise verify and pin GitHub Actions to full-length commit SHAs, and review permissions and secret exposure. https://docs.github.com/en/actions/reference/security/secure-use
- Google SRE Workbook, *Canarying Releases*: partial, time-limited rollout and comparison can reduce release risk when suitable signals and controls exist. Do not recommend canary deployment where the platform lacks the capability or no owner-approved stop/rollback operator exists. https://sre.google/workbook/canarying-releases/

## LocalEats primary sources inspected

- Customer repository: https://github.com/mehey9184-maker/LocalEats-app
  - `AGENTS.md`
  - `package.json`
  - `docs/LOCALEATS_SCALABLE_IDEA_REGISTER.md`
  - `docs/L3_P3_MOTION_FEEDBACK_NAVIGATION_20261122.md`
  - `docs/LOCALEATS_SIGNUP_TO_HOME_UX_2026-11-22.md`
  - `docs/L3_N8U_S_CURRENT_MAIN_DISTANT_BROWSE_RECOVERY.md`
  - `tests/l3-p1-p4-integration.test.mjs`
- Merchant/API repository: https://github.com/mehey9184-maker/LocalEats-Dashboard.2
  - `AGENTS.md`
  - `package.json`
  - `.agents/product-marketing.md`
  - `Vendor_LocalEats_App_Functionality_Documentation.md`
  - `docs/LOCALEATS_PRODUCTION_RELEASE_READINESS_2026-11-21.md`

## Limits

Repository files and readiness reports are mutable. A fetched `main` document proves only its fetched content at the inspection time; it does not prove deployed state, live service behaviour, user acceptance or current Production flags. Re-check exact branch/commit and live target evidence before acting. No production resources were changed during this skill review.
