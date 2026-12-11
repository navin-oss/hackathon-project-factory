---
name: database-design
description: Designs database schema, migrations, indexes, and seed/demo data safely. Use when modelling entities, choosing SQL vs NoSQL, or changing schema.
---

# Database Design Skill

## Inputs
Entities and relationships from architecture, query patterns, data sensitivity, hosting constraints.

## Workflow
1. Model from access patterns: list the top queries first, then design tables/collections to serve them.
2. Choose SQL vs NoSQL by data shape and consistency needs, and record why in `docs/DECISIONS.md`.
3. Define primary/foreign keys, uniqueness, nullability, defaults, and check constraints in the schema — not only in app code.
4. Add indexes for real query patterns; verify with EXPLAIN or equivalent on representative data.
5. Ship migrations for every schema change; never rely on manual database edits. Test migration up (and down where supported).
6. Seed demo data only when needed, clearly labelled as demo, with no real personal data.
7. Plan backups/exports for demo day and a reset path if demo data gets corrupted.

## Deliverables
Schema + migrations, seed script (if any), data dictionary in `docs/ARCHITECTURE.md`.

## Quality checks
- Fresh database can be created and migrated from documented commands.
- No N+1 queries on the core journey.
- Sensitive fields are minimised, encrypted where required, and never logged.

## Guardrails
Do not commit local database files or real user data. Do not drop tables without explicit approval.
