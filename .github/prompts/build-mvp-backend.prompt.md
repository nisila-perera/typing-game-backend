---
agent: agent
description: Build the MVP FastAPI + MySQL backend for the typing speed platform step by step
---

Build the minimum viable backend for the "Typing Speed Improvement Platform for Coders" using Python FastAPI and a local MySQL database.

Use the following product requirements from the project brief:

- Users can register and log in
- Users practice by typing approved code snippets
- Progress and typing performance are tracked
- Users can submit their own snippets
- Admins review submissions and assign difficulty
- A top 10 leaderboard exists
- Badge metadata includes the user name and snippet name
- Each user has a dashboard with progress statistics

Use this implementation approach exactly:

1. Start by scaffolding the project structure for a clean FastAPI service.
Create:
- `app/main.py`
- `app/api/v1/routes/`
- `app/core/`
- `app/db/`
- `app/models/`
- `app/schemas/`
- `app/services/`
- `app/repositories/`
- `app/tests/`
- `alembic/`
- `pyproject.toml`
- `.env.example`

2. Set up configuration and database connectivity.
- Use environment variables for app settings and local MySQL credentials
- Configure SQLAlchemy 2.x for MySQL
- Add a session dependency for FastAPI
- Prepare Alembic migration support

3. Design the initial MVP schema.
Create models and migrations for:
- users
- code_snippets
- snippet_submissions
- practice_sessions
- badges

Use clear enums or constrained values for:
- user roles
- snippet difficulty
- snippet approval status
- submission review status

4. Implement authentication before anything else.
- Register endpoint
- Login endpoint
- Password hashing
- JWT bearer authentication
- Current user dependency
- Admin role check

5. Implement snippet and practice APIs.
- Endpoint to fetch approved snippets or a random approved snippet
- Endpoint to start a practice session
- Endpoint to complete a practice session
- On completion, compute accuracy, WPM or CPM, and syntax-per-minute
- Persist the final typed content and calculated metrics

6. Implement snippet submission and admin review.
- Authenticated users can submit snippets
- Admin can list pending submissions
- Admin can approve or reject submissions
- When approved, create or promote an approved `code_snippets` record with difficulty assigned

7. Implement dashboard and leaderboard.
- Dashboard should return a compact user summary:
  - total completed sessions
  - average accuracy
  - average speed
  - best run
  - recent sessions
- Leaderboard should return top 10 entries using one simple documented ranking rule
- Include snippet title and badge metadata

8. Add local seed data and basic docs.
- Seed one admin user
- Seed a few approved snippets
- Document how to connect to the local MySQL instance
- Document required environment variables

9. Add tests for the critical flows.
At minimum cover:
- registration and login
- unauthorized vs admin review access
- submission approval flow
- practice completion metrics
- leaderboard ordering

10. Keep the implementation intentionally minimal.
- Do not add Docker for MySQL
- Do not add Redis, Celery, WebSockets, OAuth, or cloud integrations
- Do not add frontend code
- Do not build more than the PDF requires for the first iteration

Coding constraints:

- Use explicit Python type hints
- Use Pydantic v2 models for request and response schemas
- Keep routers thin and services focused
- Add migrations for each schema change
- Use timezone-aware UTC timestamps
- Keep code readable and easy to extend

Decision rules for ambiguity:

- Choose the simplest implementation that satisfies the PDF
- Document assumptions briefly in comments or README notes
- Prefer stable REST endpoints over clever abstractions

Execution style:

- Work step by step
- After each major step, summarize what was created and what remains
- Run or suggest the smallest useful verification for each step
- If a requirement is underspecified, state the assumption and continue
