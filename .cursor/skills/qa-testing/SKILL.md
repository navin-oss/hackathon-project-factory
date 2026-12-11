---
name: qa-testing
description: Plans and runs unit, integration, end-to-end, accessibility, and manual testing with honest reporting. Use before demo/submission and after every milestone.
---

# QA Testing Skill

## Inputs
Acceptance criteria, core journey, supported devices/browsers, deadline.

## Workflow
1. Build a test matrix from acceptance criteria: happy path, invalid input, empty states, unauthorized access, external-service failure, slow network.
2. Unit-test core business logic; integration-test critical API routes; end-to-end test the core journey.
3. Test responsive layouts and keyboard/accessibility behaviour on the main screens.
4. Run formatting, lint, type check, tests, and production build. Fix root causes — never delete tests or disable checks to go green.
5. Do a clean-checkout run: clone fresh, follow the README exactly, confirm the demo works.
6. Record exact commands and actual results (passed / failed / skipped / not run) in `PROJECT_PROGRESS.md`.

## Deliverables
Test suite, test report with real results, known-issues list with severity.

## Quality checks
- The demo journey passes end-to-end without manual fixes.
- Flaky tests are investigated, not retried into silence.
- Mocks are labelled; mocked success is never reported as real integration.

## Guardrails
Never claim a test passed unless it was executed and its output inspected.
