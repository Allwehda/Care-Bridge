# Privacy, Security, and Safety Principles

CareBridge NG concerns a domain where mishandling information or implying clinical capability can cause real harm. These principles are mandatory design constraints, not optional enhancements.

## Current development rule: synthetic data only

Do not add real patient names, phone numbers, addresses, medical histories, prescriptions, test results, images, or other identifiable health information to this repository, its issues, pull requests, discussions, test fixtures, or demo environments.

Use clearly fictional records. Avoid examples that accidentally reproduce real people's information.

## Privacy principles

- Define a specific purpose before collecting any data.
- Minimize data fields and retention.
- Make consent and its scope explicit where relevant.
- Restrict access by role and need.
- Avoid exposing sensitive values in URLs, analytics, logs, screenshots, or error messages.
- Define deletion, correction, retention, and access processes before any real-data pilot.
- Assess applicable Nigerian data-protection requirements with qualified advice before deployment.

## Security principles

Future implementations should consider strong authentication and authorization; least-privilege access and secure session handling; encryption in transit and appropriate protection at rest; input validation and safe error handling; secret management outside source control; dependency review and timely security updates; audit logging that avoids recording unnecessary sensitive content; backups, recovery, and incident response; threat modeling and security testing before deployment.

These are design requirements, not claims that the current repository implements these controls.

## Clinical safety

The initial prototype is not a medical device or clinical service. It must not provide diagnoses, treatment recommendations, prescriptions, or emergency triage. Any future clinical workflow must be developed with qualified professionals and subjected to appropriate validation and review.

## Regulatory review

Before processing real health information or operating a service, the project must identify and assess applicable Nigerian laws, regulations, professional requirements, and relevant technical standards. This repository is not legal or regulatory advice.

## Reporting

Please follow SECURITY.md for vulnerability reporting. Never publish secrets or real patient data in a public issue.
