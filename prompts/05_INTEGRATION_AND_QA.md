# Prompt — Integrate Everything and Test It

```text
Act as a QA engineer and integration lead. Read PROJECT_BRIEF.md, AGENTS.md, acceptance criteria, and the qa-testing and security-review skills.

1. Prove one complete end-to-end journey: user action -> frontend -> backend -> database/AI service -> response -> visible UI result, using real services, not mocks.
2. Test valid input, invalid input, empty states, unauthorized access, external-service failure, and slow/offline behaviour.
3. Check responsive layouts and keyboard/accessibility behaviour on main screens.
4. Run formatting, lint, type check, unit/integration/e2e tests, and production build. Fix root causes; do not delete tests or disable checks.
5. Scan the repo and git history for secrets, real personal data, local databases, and build artifacts.
6. Do a clean-checkout run following only the README. Fix every step that fails.
7. Record exact commands and actual results (passed/failed/skipped/not run) plus known issues by severity in PROJECT_PROGRESS.md.

Report honestly what is verified, what is mocked, and what remains untested.
```
