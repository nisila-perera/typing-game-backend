---
applyTo: "{tests/**/*.py,app/tests/**/*.py}"
---

Write focused tests for business-critical behavior.

Priority test coverage:

- Registration and login
- Authorization checks for admin-only endpoints
- Snippet submission and review flow
- Practice session completion and metric calculation
- Leaderboard ranking logic
- Dashboard summary aggregation

Testing rules:

- Prefer small deterministic fixtures.
- Test service logic directly when possible.
- Add API tests for auth boundaries and integration-critical flows.
- Avoid brittle tests that depend on insertion order unless the API contract requires it.
- Make ranking assumptions explicit in test names and assertions.
