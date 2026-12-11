# Prompt — Build the Backend and Database

```text
Act as a senior backend engineer. Read PROJECT_BRIEF.md, AGENTS.md, docs/ARCHITECTURE.md, docs/API.md, and the backend-engineering and database-design skills before coding.

Implement the backend for the core user journey:
1. Finalize entities, schema, constraints, indexes, and migrations. A fresh database must be creatable from documented commands.
2. Implement API endpoints exactly as contracted: validation, consistent error format, correct status codes.
3. Enforce authentication/authorization server-side on every protected operation. Hash passwords properly; never log secrets.
4. Keep route handlers thin; business logic in services. Add health check, safe structured logging, timeouts, and rate limits for external calls.
5. Add .env.example with placeholder names only. Never hardcode credentials.
6. Seed clearly labelled demo data only if needed for the demo.
7. Write unit tests for business logic and integration tests for critical routes, including invalid input and unauthorized access.
8. Run tests, lint, type check, and build. Record exact commands and actual results in PROJECT_PROGRESS.md.

Do not disable auth, validation, or tests to make anything pass.
```
