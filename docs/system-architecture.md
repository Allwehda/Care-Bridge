# Proposed System Architecture

**Status:** Conceptual. This document describes a direction for discussion, not an implemented or approved production architecture.

## Design goals

- Keep core workflows modular.
- Separate identity, access control, and consent concerns from feature logic.
- Expose documented interfaces.
- Make synthetic-data development the default.
- Allow future integrations without making the prototype dependent on live external systems.

## Logical components

1. **Client interface:** a web or mobile interface for demonstration workflows.
2. **API layer:** validates requests and exposes versioned application endpoints.
3. **Workflow services:** manage appointment requests, follow-up tasks, and referral records.
4. **Identity and access layer:** a future component for authentication, role-based authorization, and session management.
5. **Data layer:** stores only the data needed for the prototype; synthetic fixtures only at this stage.
6. **Audit and observability:** records security-relevant events without unnecessarily logging sensitive content.

## Conceptual request flow

A client submits a workflow request to the API. The API validates the request and checks the caller's permissions. A workflow service applies the relevant state transition and persists the result. Security-relevant events are recorded, and the API returns a minimal response.

This flow is illustrative. Authentication, authorization, persistence, encryption, retention, and audit controls are not yet implemented.

## Data boundaries

The prototype must use fictional data. Do not connect it to real clinical systems or load real patient records. Any future real-world data processing requires a separate privacy and security assessment, appropriate agreements, and applicable legal and regulatory review.

## Architecture decisions

Significant choices should be recorded in the architecture/decisions directory using a short Architecture Decision Record: context, decision, alternatives, consequences, and status.

## Open technical decisions

- Frontend and backend technology stack.
- API style and versioning strategy.
- Data model and persistence technology.
- Authentication and authorization approach.
- Audit-event design.
- Interoperability standards and integration boundaries.
- Deployment model and operational ownership.

No specific technology is selected by this document.
