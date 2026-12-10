# ADR 0001: Infrastructure-oriented project scope

- **Status:** Accepted as initial direction
- **Date:** 2026-12-10

## Context

The project needs a clear identity and a manageable starting point. A broad consumer telemedicine application would require extensive clinical, operational, legal, and regulatory decisions before meaningful implementation.

## Decision

CareBridge NG will begin as an open-source, infrastructure-oriented project exploring reusable building blocks for digital-health workflows in Nigeria.

The initial proof of concept will be non-clinical and use synthetic data only. It will not provide diagnosis, treatment recommendations, prescribing, or emergency triage.

## Alternatives considered

1. **Launch a consumer telemedicine service immediately.** Rejected because the project does not yet have the clinical governance, operational capacity, validation, or compliance work needed.
2. **Build a single-purpose appointment booking app.** Not selected as the overall project identity because it would not express the longer-term goal of reusable foundations.
3. **Start with reusable infrastructure and a narrow demonstrator.** Selected because it supports incremental learning and review.

## Consequences

- Early work prioritizes documentation, stakeholder validation, architecture, and a narrow prototype.
- Clinical and regulatory assumptions must be reviewed before any real-world use.
- The project must clearly distinguish planned capabilities from implemented functionality.
