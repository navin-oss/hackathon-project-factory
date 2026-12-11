---
name: github-workflow
description: Sets up and maintains a professional GitHub workflow including repository hygiene, branches, commits, issues, pull requests, CI, security files, and collaboration practices. Use when preparing or maintaining a GitHub repository.
---
# GitHub Workflow Skill

## Repository setup
- Create a meaningful README, `.gitignore`, `.env.example`, license only when chosen, and contribution guidance.
- Use issue templates for bugs/features and a pull request template with scope, evidence, tests, and risks.
- Add `SECURITY.md` with a private reporting method appropriate to the project; do not invent an email address.
- Add `CODE_OF_CONDUCT.md` only when the project owner chooses a recognized policy.
- Use `CODEOWNERS` only with confirmed GitHub usernames/team slugs.

## Branch and review workflow
1. Inspect `git status`, remotes, current branch, and uncommitted changes.
2. Use focused branches such as `feat/<short-name>`, `fix/<short-name>`, or `docs/<short-name>`.
3. Use Conventional Commits unless project conventions differ.
4. Make small commits that describe one logical change.
5. Review diffs for secrets, generated files, unrelated edits, and tests.
6. Prepare a PR with problem, solution, screenshots, tests, risks, and migration notes.
7. Never force-push, rewrite published history, push, or merge without explicit permission.

## CI and security
- Run formatting, lint, type checks, tests, and build in GitHub Actions.
- Use least-privilege workflow permissions and pin third-party actions to trusted versions/SHAs where the team policy requires it.
- Add Dependabot or CodeQL only after adapting configuration to the actual language and repository.
- Do not commit real `.env`, tokens, personal data, database files, caches, or build artifacts.
- Do not claim Actions passed without inspecting the workflow run.
