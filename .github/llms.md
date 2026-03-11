# Typing Speed Platform Backend

## Product Summary

Build the backend for a coding-focused typing practice platform. Users practice by typing code snippets exactly as shown, track their performance over time, submit their own snippets, and compete on a leaderboard for badge rewards.

This context is derived from the project PDF titled **Typing Speed Improvement Platform for Coders**.

## MVP Features

1. Authentication
- Register with email, username, and password
- Log in and receive a bearer token
- Support `user` and `admin` roles

2. Practice mode backend
- Serve approved code snippets for practice
- Optionally filter by difficulty or language
- Start a practice session
- Complete a practice session by submitting the final typed text and elapsed time
- Compute and persist metrics such as:
  - accuracy
  - gross WPM or CPM
  - net WPM or CPM
  - syntax-per-minute metric for code-oriented progress reporting

3. Dashboard
- User totals and averages
- Recent sessions
- Best runs
- Progress grouped by difficulty or language if available

4. Snippet submission and review
- Authenticated users submit snippets
- Admin reviews submissions
- Admin assigns difficulty and status
- Approved submissions become available in the practice pool

5. Leaderboard and badges
- Expose a top 10 leaderboard
- Keep the ranking rule simple and explicit for MVP
- Include the winning snippet name in leaderboard or badge metadata
- Store badge metadata even if GitHub badge publishing is deferred

## Suggested MVP Ranking Rule

For MVP, rank users by their best valid completed run on an approved snippet and expose the associated snippet name. This is simple to implement, easy to explain, and aligns with the PDF's "fastest users" requirement.

## Core Entities

- `users`
  - id
  - email
  - username
  - password_hash
  - role
  - created_at

- `code_snippets`
  - id
  - title
  - language
  - difficulty
  - content
  - source_type
  - status
  - submitted_by_user_id
  - approved_by_user_id
  - created_at
  - approved_at

- `practice_sessions`
  - id
  - user_id
  - snippet_id
  - started_at
  - completed_at
  - elapsed_seconds
  - typed_content
  - accuracy
  - gross_wpm
  - net_wpm
  - syntax_per_minute
  - is_completed

- `snippet_submissions`
  - id
  - user_id
  - title
  - language
  - proposed_difficulty
  - content
  - review_status
  - admin_notes
  - reviewed_by_user_id
  - reviewed_at
  - created_at

- `badges`
  - id
  - user_id
  - snippet_id
  - label
  - rank_position
  - awarded_at

## API Surface

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/users/me`
- `GET /api/v1/snippets/random`
- `GET /api/v1/snippets`
- `POST /api/v1/practice-sessions`
- `POST /api/v1/practice-sessions/{session_id}/complete`
- `GET /api/v1/dashboard/me`
- `GET /api/v1/leaderboard`
- `POST /api/v1/snippet-submissions`
- `GET /api/v1/snippet-submissions/me`
- `GET /api/v1/admin/snippet-submissions`
- `PATCH /api/v1/admin/snippet-submissions/{submission_id}`

## Technical Direction

- FastAPI for REST APIs
- SQLAlchemy 2.x with MySQL
- Alembic migrations
- Pydantic v2 schemas
- Local `.env` configuration
- Seed scripts for admin user and starter snippets
- Pytest for tests

## Constraints

- Use the local MySQL installation
- Keep the first version small and maintainable
- Avoid unnecessary infrastructure
- Prefer explicit schema and service layers over magic
- Make assumptions visible when the PDF does not define a detail
