This repository is the backend for the "Typing Speed Improvement Platform for Coders" described in the project PDF.

Primary stack:
- Python with FastAPI
- MySQL using the developer's local MySQL installation, not Docker-managed MySQL unless explicitly requested
- SQLAlchemy 2.x ORM
- Alembic for schema migrations
- Pydantic v2 for request/response models

Product goals from the source brief:
- Users can register, log in, and practice typing code snippets
- Practice uses approved code snippets from the database
- Users submit a finished typing result and the backend computes progress metrics
- Users can view dashboard statistics and leaderboard results
- Users can submit their own snippets for admin review
- Admins approve or reject submissions and assign difficulty
- Top 10 users receive badge metadata that includes their name and snippet name

Build the minimum viable backend first. Favor a clean, testable implementation over feature breadth.

Default MVP scope:
- Authentication with user and admin roles
- CRUD/read APIs for approved snippets needed by practice mode
- Practice session lifecycle: start, complete, store metrics
- User dashboard summary
- Leaderboard endpoint for top 10 runs or users using one clear and documented ranking rule
- Snippet submission endpoint for users
- Admin review endpoints for submissions
- Badge metadata endpoint or persisted badge records

Non-goals unless explicitly requested:
- WebSocket keystroke streaming
- Real GitHub badge publishing or GitHub OAuth
- Notifications, emails, Redis, queues, object storage, or cloud services
- Complex social features, friends, or achievements beyond the basic badge/leaderboard flow

Project structure expectations:
- Keep FastAPI routers thin
- Put business rules in services
- Keep database models separate from API schemas
- Use explicit typing throughout
- Use environment variables for configuration
- Prefer deterministic, idempotent seed data for local setup

Recommended backend layout:
- `app/main.py`
- `app/api/`
- `app/core/`
- `app/db/`
- `app/models/`
- `app/schemas/`
- `app/services/`
- `app/repositories/`
- `app/tests/`
- `alembic/`

Implementation rules:
- Use snake_case for Python names, table names, and JSON fields unless an external contract requires otherwise
- Use timezone-aware UTC datetimes
- Store source code snippets as text without altering formatting
- Validate all incoming payloads with Pydantic models
- Return explicit response models from FastAPI endpoints
- Add migrations for every schema change
- Prefer simple synchronous SQLAlchemy sessions for the MVP unless the repo already standardizes on async
- Do not invent infrastructure that the project has not asked for

Database guidance:
- Design for MySQL compatibility first
- Use `utf8mb4`
- Add indexes for foreign keys and leaderboard/dashboard query paths
- Use enums or constrained strings for snippet difficulty, submission status, and user role
- Enforce uniqueness where it matters, especially `users.email`

Testing guidance:
- Add focused tests for service logic and critical API flows
- Prioritize auth, snippet submission review, practice completion, and leaderboard calculations
- Do not skip tests for ranking or metric calculations

If requirements are ambiguous, choose the simplest implementation that still matches the PDF and document the assumption in code comments or README notes.
