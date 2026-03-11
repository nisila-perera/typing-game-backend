from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models.code_snippet import CodeSnippet, SnippetDifficulty, SnippetSourceType, SnippetStatus


def test_complete_practice_session_tracks_metrics(client: TestClient, db_session: Session) -> None:
    snippet = CodeSnippet(
        title="Hello World",
        language="python",
        difficulty=SnippetDifficulty.BEGINNER,
        content="print('hello world')\n",
        source_type=SnippetSourceType.SEEDED,
        status=SnippetStatus.APPROVED,
    )
    db_session.add(snippet)
    db_session.commit()
    db_session.refresh(snippet)

    client.post(
        "/api/v1/auth/register",
        json={
            "email": "practice@example.com",
            "username": "practice",
            "password": "password123",
        },
    )
    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "practice@example.com",
            "password": "password123",
        },
    )
    token = login_response.json()["access_token"]

    start_response = client.post(
        "/api/v1/practice-sessions",
        json={"snippet_id": snippet.id},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert start_response.status_code == 201
    session_id = start_response.json()["id"]

    complete_response = client.post(
        f"/api/v1/practice-sessions/{session_id}/complete",
        json={
            "typed_content": "print('hello world')\n",
            "elapsed_seconds": 12.0,
        },
        headers={"Authorization": f"Bearer {token}"},
    )
    assert complete_response.status_code == 200
    payload = complete_response.json()
    assert payload["exact_match"] is True
    assert payload["is_completed"] is True
    assert payload["accuracy"] == 100.0
    assert payload["net_wpm"] > 0
