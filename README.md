# CareBridge NG

**Open-source building blocks for more accessible digital healthcare in Nigeria.**

CareBridge NG is an early-stage, open-source initiative exploring the infrastructure, software patterns, and developer tools needed to help build safe, adaptable digital-health services for Nigerian communities.

The goal is not to create another standalone telemedicine app. It is to develop reusable foundations that healthcare providers, developers, and health-tech teams can adapt when building services such as remote consultations, care navigation, follow-up workflows, and referrals.

> **Project status: Early design and prototyping.** CareBridge NG is not a live healthcare service and is not currently intended for clinical use. There are no real patient records, clinical deployments, or validated medical workflows in this repository.

## Why this project?

Digital healthcare products need more than a video-call screen. They need dependable ways to represent patients and providers, manage consent, coordinate appointments, protect sensitive information, support continuity of care, and connect remote interactions to appropriate in-person services.

Building these foundations repeatedly can slow down teams and lead to fragmented experiences. CareBridge NG aims to explore shared, modular building blocks that can be reviewed, improved, and reused.

## What we're exploring

The initial scope is intentionally small and technology-agnostic:

- **Care access and navigation:** workflows for requesting help and finding an appropriate next step.
- **Consultation coordination:** appointment and remote-consultation lifecycle concepts.
- **Follow-up and referrals:** ways to support continuity and hand-off to in-person care.
- **Patient information:** minimal, purpose-limited information models and record-access patterns.
- **Provider workflows:** concepts for provider identity, roles, and availability.
- **Developer foundations:** documented interfaces, reusable components, test fixtures, and implementation guidance.

Clinical decision-making, diagnosis, prescribing, and emergency response are out of scope for the initial prototype. Any future clinical functionality would require qualified clinical oversight, appropriate validation, and legal and regulatory review before real-world use.

## Repository map

| Path | Purpose |
| --- | --- |
| `docs/project-overview.md` | Vision, goals, and project boundaries |
| `docs/problem-statement.md` | The problem this project is exploring |
| `docs/product-requirements.md` | Initial functional and non-functional requirements |
| `docs/system-architecture.md` | Proposed logical architecture |
| `docs/privacy-and-security.md` | Privacy, security, and safety principles |
| `docs/roadmap.md` | Staged development plan |
| `architecture/decisions/` | Architecture decision records |
| `prototype/backend/` | FastAPI care-request and appointment workflow prototype |
| `tests/` | Future automated tests |

## Guiding principles

1. **Safety before features.** Do not imply that software can replace professional clinical judgement.
2. **Privacy by design.** Collect the minimum information needed for a defined purpose.
3. **Security by default.** Treat health-related information as highly sensitive.
4. **Interoperability.** Prefer documented, modular interfaces over tightly coupled components.
5. **Local relevance.** Validate assumptions with Nigerian healthcare professionals and intended users rather than designing from assumptions.
6. **Transparency.** Document limitations, open questions, and design decisions.
7. **Open collaboration.** Make the work understandable and useful to contributors with different backgrounds.

## Current status

This repository contains the project foundation and a small FastAPI proof of concept for a synthetic care-request and appointment workflow. The prototype uses in-memory storage and has no authentication, persistent database, or clinical functionality. The architecture remains provisional. No production deployment, clinical validation, partnerships, or adoption is being claimed. See `prototype/backend/README.md` for setup and limitations.

See the [roadmap](docs/roadmap.md) for planned milestones and [contributing guide](CONTRIBUTING.md) for ways to participate.

## Getting involved

You can help by:

- Reviewing the problem statement and identifying missing local context.
- Suggesting improvements to requirements and architecture.
- Raising focused issues with evidence, use cases, or questions.
- Contributing documentation, tests, or prototype code.
- Helping review privacy, security, accessibility, and clinical-safety assumptions.

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. For security concerns, follow [SECURITY.md](SECURITY.md).

## Important notice

CareBridge NG is a software-development project, not a healthcare provider. Nothing in this repository is medical advice, a diagnosis, a prescription, or an emergency service. Do not submit real patient information, personal health information, credentials, or other sensitive data through issues, discussions, pull requests, or prototype environments.

If someone may be experiencing a medical emergency, they should seek urgent help from an appropriate local emergency service or healthcare facility.

## License

The project is released under the [MIT License](LICENSE), unless a file or third-party dependency states otherwise.
