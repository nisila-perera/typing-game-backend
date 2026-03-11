---
applyTo: "{alembic/**/*.py,app/models/**/*.py,app/db/**/*.py,app/repositories/**/*.py,**/*seed*.py}"
---

This repository targets a local MySQL database.

Database rules:

- Design tables and queries for MySQL first.
- Use `utf8mb4` compatible text storage.
- Use snake_case table and column names.
- Add indexes for foreign keys and common filter paths.
- Add unique constraints where business rules require them, especially on `users.email` and any other public identifiers.
- Use explicit lengths for `VARCHAR` columns.
- Store code snippet content in `TEXT` or another appropriate large-text column without altering formatting.
- Use enum-like constrained values for roles, snippet difficulty, snippet status, and review status.
- Add `created_at` and `updated_at` columns where lifecycle tracking matters.

Migration rules:

- Every schema change must have an Alembic migration.
- Keep migrations small and readable.
- Do not combine unrelated schema changes in one migration.
- Seed logic must be idempotent so local setup can be rerun safely.

MVP schema priorities:

- `users`
- `code_snippets`
- `snippet_submissions`
- `practice_sessions`
- `badges`

When calculating leaderboard or dashboard metrics:

- Prefer fields that can be queried efficiently in MySQL.
- Add supporting indexes instead of relying on full table scans.
