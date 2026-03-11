from sqlalchemy import select

from app.core.security import get_password_hash
from app.db.session import SessionLocal
from app.models.code_snippet import CodeSnippet, SnippetDifficulty
from app.models.user import User, UserRole
from app.services.snippet_service import SnippetService


SEED_SNIPPETS = [
    {
        "title": "Python For Loop",
        "language": "python",
        "difficulty": SnippetDifficulty.BEGINNER,
        "content": "for index in range(3):\n    print(index)\n",
    },
    {
        "title": "FastAPI Route",
        "language": "python",
        "difficulty": SnippetDifficulty.INTERMEDIATE,
        "content": "@router.get('/health')\ndef healthcheck():\n    return {'status': 'ok'}\n",
    },
    {
        "title": "JavaScript Async Function",
        "language": "javascript",
        "difficulty": SnippetDifficulty.INTERMEDIATE,
        "content": "async function loadData() {\n  const response = await fetch('/api/data');\n  return response.json();\n}\n",
    },
]


def seed() -> None:
    with SessionLocal() as db:
        admin_user = db.scalar(select(User).where(User.email == "admin@example.com"))
        if not admin_user:
            admin_user = User(
                email="admin@example.com",
                username="admin",
                password_hash=get_password_hash("admin12345"),
                role=UserRole.ADMIN,
            )
            db.add(admin_user)
            db.commit()
            db.refresh(admin_user)

        snippet_service = SnippetService(db)
        existing_titles = set(db.scalars(select(CodeSnippet.title)))
        for item in SEED_SNIPPETS:
            if item["title"] in existing_titles:
                continue
            snippet_service.create_seeded_snippet(
                title=item["title"],
                language=item["language"],
                difficulty=item["difficulty"],
                content=item["content"],
            )


if __name__ == "__main__":
    seed()
