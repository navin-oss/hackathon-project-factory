---
name: backend-engineering
description: Implements backend APIs, business logic, authentication, validation, and error handling. Use for server-side features, REST/GraphQL APIs, and service logic.
---

# Backend Engineering Skill

## Inputs
API contract, data model, auth requirements, external service constraints.

## Workflow
1. Keep route/controller code thin; put business rules in services with clear boundaries.
2. Validate all untrusted input at the boundary; return consistent error shapes and correct HTTP status codes.
3. Enforce authentication and authorization server-side on every protected operation — never trust the UI.
4. Hash passwords with a modern algorithm, use secure session/token handling, and never log secrets or tokens.
5. Add health check, structured logging without sensitive data, timeouts, bounded retries, and rate limits for external calls.
6. Make operations idempotent where retries are expected (payments, submissions, webhooks).
7. Write unit tests for business logic and integration tests for critical routes, including unauthorized and invalid-input cases.

## Deliverables
Working API matching `docs/API.md`, tests, `.env.example` with placeholders only, run instructions in README.

## Quality checks
- Contract and implementation agree; frontend types updated in the same change.
- Error responses never leak stack traces or internal details.
- App starts from a clean checkout using documented commands.

## Guardrails
Never hardcode credentials. Never disable auth or validation to make a demo pass.
