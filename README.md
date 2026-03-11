# Typing Speed App Backend

Minimal FastAPI + MySQL backend for the **Typing Speed Improvement Platform for Coders**.

## MVP scope

- Authentication with user and admin roles
- Approved snippet practice flow
- Practice session tracking and metrics
- User snippet submission and admin review
- Dashboard summary
- Leaderboard and badge metadata

## Local setup

### Prerequisites

- Python 3.13+
- MySQL 8+ running locally (the app does **not** use Docker-managed MySQL unless you choose to)

### Steps

**1. Clone and create a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
```

**2. Configure environment variables**

```bash
cp .env.example .env
```

Edit `.env` and set your local MySQL credentials. The `SECRET_KEY` should be changed to a random string before running any non-local environment.

> **Note:** If your MySQL password contains special characters (e.g. `@`, `#`, `%`), set them in the `MYSQL_*` variables — the app URL-encodes them automatically. Do **not** put the raw password in a `DATABASE_URL` override if it contains those characters.

**3. Create the database**

```sql
CREATE DATABASE typing_speed_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

Or with the MySQL CLI:

```bash
mysql -u root -p -e "CREATE DATABASE IF NOT EXISTS typing_speed_app CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
```

**4. Run database migrations**

```bash
alembic upgrade head
```

**5. Seed starter data**

```bash
python scripts/seed.py
```

This creates a default admin user and three sample code snippets. Seed credentials:

| Field    | Value               |
|----------|---------------------|
| Email    | admin@example.com   |
| Password | admin12345          |
| Role     | admin               |

**6. Start the development server**

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.  
Interactive docs: `http://localhost:8000/docs`

---

## Environment variables

| Variable                    | Default            | Description                                       |
|-----------------------------|--------------------|---------------------------------------------------|
| `MYSQL_HOST`                | `127.0.0.1`        | MySQL host                                        |
| `MYSQL_PORT`                | `3306`             | MySQL port                                        |
| `MYSQL_USER`                | `root`             | MySQL user                                        |
| `MYSQL_PASSWORD`            | *(empty)*          | MySQL password (special characters are safe)      |
| `MYSQL_DATABASE`            | `typing_speed_app` | Database name                                     |
| `DATABASE_URL`              | *(unset)*          | Optional full override; takes precedence if set   |
| `SECRET_KEY`                | `change-me`        | JWT signing key — **change before deploying**     |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | `1440`           | Access token lifetime in minutes (default 24 h)   |

## MySQL notes

- Requires MySQL 8+. The `cryptography` package (included in dependencies) is required for MySQL 8's `caching_sha2_password` authentication.
- All tables use `utf8mb4` for full Unicode support.
- The connection string is built from `MYSQL_*` variables with URL-encoding applied, so passwords with special characters work correctly.
