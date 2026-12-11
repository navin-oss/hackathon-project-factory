# Architecture — <Project Name>

## System context
<Mermaid diagram: users, frontend, backend, database, external/AI services, trust boundaries>

## Components
| Component | Responsibility | Technology | Why |
|---|---|---|---|

## Data flow (core journey)
1. User action -> 2. Frontend -> 3. API -> 4. Database/AI -> 5. Response -> 6. UI result

## Data model
Entities, relationships, key constraints, sensitive fields and how they are protected.

## Auth & security
Authentication, authorization rules, validation, rate limits, secret handling.

## Failure modes
External service down, database unavailable, slow network: behaviour + fallback for each.

## Deployment
Hosting, environments, migrations, health check, rollback.
