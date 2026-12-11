---
name: security-review
description: Reviews a hackathon project for secrets, auth, input handling, dependency, and privacy risks. Use before publishing a repo, deploying, or demoing with real data.
---

# Security Review Skill

## Inputs
Repository, architecture, data types handled, deployment target.

## Workflow
1. Secret scan: search code, history, configs, screenshots, and slides for keys, tokens, and passwords. Rotate anything exposed; removing the line is not enough.
2. Check `.gitignore` covers `.env`, local databases, logs, and build artifacts; `.env.example` contains placeholders only.
3. Review authn/authz on every protected route, password hashing, session/token expiry, and CORS configuration.
4. Check input validation, SQL/NoSQL injection, XSS, CSRF (where cookies are used), file-upload limits, and rate limiting.
5. Review dependencies for known vulnerabilities; update or document accepted risk.
6. Minimise personal data: collect less, retain briefly, never log sensitive fields, and state privacy behaviour honestly in the README.
7. Verify error messages and logs do not leak internals.

## Deliverables
Findings list by severity with fixes applied or explicitly accepted, secret-scan result.

## Quality checks
- No real credentials anywhere in the repo or its history.
- An unauthenticated user cannot reach protected data by guessing URLs/IDs.
- Demo accounts/data contain no real personal information.

## Guardrails
Do not publish a repo or deploy publicly until exposed secrets are rotated. Report risk plainly; do not minimise.
