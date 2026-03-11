from fastapi.testclient import TestClient

from app.models.code_snippet import SnippetDifficulty


def test_submission_approval_flow(client: TestClient, admin_user: object) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "submitter@example.com",
            "username": "submitter",
            "password": "password123",
        },
    )
    user_login = client.post(
        "/api/v1/auth/login",
        json={
            "email": "submitter@example.com",
            "password": "password123",
        },
    )
    user_token = user_login.json()["access_token"]

    submission_response = client.post(
        "/api/v1/snippet-submissions",
        json={
            "title": "List Comprehension",
            "language": "python",
            "proposed_difficulty": SnippetDifficulty.BEGINNER.value,
            "content": "numbers = [number for number in range(5)]\n",
        },
        headers={"Authorization": f"Bearer {user_token}"},
    )
    assert submission_response.status_code == 201
    submission_id = submission_response.json()["id"]

    admin_login = client.post(
        "/api/v1/auth/login",
        json={
            "email": "admin@example.com",
            "password": "admin12345",
        },
    )
    admin_token = admin_login.json()["access_token"]

    review_response = client.patch(
        f"/api/v1/admin/snippet-submissions/{submission_id}",
        json={
            "status": "approved",
            "difficulty": SnippetDifficulty.INTERMEDIATE.value,
            "admin_notes": "Looks good",
        },
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert review_response.status_code == 200
    assert review_response.json()["review_status"] == "approved"
    assert review_response.json()["approved_snippet_id"] is not None
