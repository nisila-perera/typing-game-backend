---
applyTo: "**/*.py"
---

Use Python with FastAPI, Pydantic v2, SQLAlchemy 2.x, and Alembic.

Rules for Python files in this repository:

- Add full type hints for public functions, methods, and service boundaries.
- Keep route handlers thin. Put domain logic in service classes or service functions.
- Keep SQLAlchemy models, Pydantic schemas, and API routers in separate modules.
- Use dependency injection for database sessions and authenticated users.
- Return explicit response models from FastAPI routes.
- Use timezone-aware UTC datetimes.
- Prefer clear helper functions over deeply nested route logic.
- Keep naming consistent with the product domain: user, snippet, submission, practice_session, leaderboard, badge.
- Validate all inputs through Pydantic models instead of hand-written parsing.
- Handle business-rule failures with explicit exceptions and mapped HTTP responses.

For the MVP backend, prefer:

- Synchronous SQLAlchemy sessions unless an existing async pattern already exists
- One clear service per business area:
  - auth
  - snippets
  - snippet submissions
  - practice sessions
  - dashboard
  - leaderboard
- Small, testable functions for metric calculations

Avoid:

- Mixing ORM models directly into response payloads
- Database access spread across routers
- Hidden side effects in utility modules
- Premature abstractions or plugin systems
