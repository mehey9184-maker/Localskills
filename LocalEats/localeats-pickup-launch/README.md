# LocalEats Customer Pickup Launch

A focused skill for reviewing, testing and preparing the LocalEats customer pickup journey. It covers Customer, API/database and Merchant handoff without treating the three repositories as one system.

## Key safety distinction

Ordinary development/QA must never create real orders or payments. A separately authorised real customer pilot is a live business operation, not synthetic QA, and has distinct consent, environment, identity, shop, payment and rollback gates.

## Contents

- `SKILL.md` — current reviewed instructions (v0.2.0).
- `SOURCE.md` — repository provenance and sync rules.
- `QUALITY_REVIEW.md` — critical assessment and remaining limitations.
- `evals/evals.json` — 26 human-graded scenario specifications, not executed results.

## Use

Invoke `$localeats-pickup-launch` for pickup-specific Customer journey, quote, checkout, pickup API integration, merchant handoff, regression or readiness work. For substantial implementation and deployment mechanics, hand off to `localeats-engineering-delivery`; use `localeats-merchant-pickup` for merchant-specific workflow details.
