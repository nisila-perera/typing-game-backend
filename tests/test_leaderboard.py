from datetime import UTC, datetime

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.core.security import get_password_hash
from app.models.code_snippet import CodeSnippet, SnippetDifficulty, SnippetSourceType, SnippetStatus
from app.models.practice_session import PracticeSession
from app.models.user import User, UserRole


def test_leaderboard_orders_by_best_completed_run(client: TestClient, db_session: Session) -> None:
    snippet = CodeSnippet(
        title="Loop",
        language="python",
        difficulty=SnippetDifficulty.BEGINNER,
        content="for i in range(3):\n    print(i)\n",
        source_type=SnippetSourceType.SEEDED,
        status=SnippetStatus.APPROVED,
    )
    db_session.add(snippet)

    user_one = User(
        email="fast@example.com",
        username="fast",
        password_hash=get_password_hash("password123"),
        role=UserRole.USER,
    )
    user_two = User(
        email="faster@example.com",
        username="faster",
        password_hash=get_password_hash("password123"),
        role=UserRole.USER,
    )
    db_session.add_all([user_one, user_two])
    db_session.commit()
    db_session.refresh(snippet)
    db_session.refresh(user_one)
    db_session.refresh(user_two)

    db_session.add_all(
        [
            PracticeSession(
                user_id=user_one.id,
                snippet_id=snippet.id,
                elapsed_seconds=20.0,
                typed_content=snippet.content,
                accuracy=100.0,
                gross_wpm=18.0,
                net_wpm=18.0,
                syntax_per_minute=75.0,
                is_completed=True,
                completed_at=datetime.now(UTC),
            ),
            PracticeSession(
                user_id=user_two.id,
                snippet_id=snippet.id,
                elapsed_seconds=10.0,
                typed_content=snippet.content,
                accuracy=100.0,
                gross_wpm=36.0,
                net_wpm=36.0,
                syntax_per_minute=150.0,
                is_completed=True,
                completed_at=datetime.now(UTC),
            ),
        ]
    )
    db_session.commit()

    response = client.get("/api/v1/leaderboard")
    assert response.status_code == 200
    payload = response.json()
    assert payload["items"][0]["username"] == "faster"
    assert payload["items"][0]["badge_label"] == "faster - Loop"
