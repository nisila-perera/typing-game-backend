from fastapi.testclient import TestClient


def test_non_admin_cannot_access_review_endpoint(client: TestClient) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "user@example.com",
            "username": "user1",
            "password": "password123",
        },
    )
    login_response = client.post(
        "/api/v1/auth/login",
        json={
            "email": "user@example.com",
            "password": "password123",
        },
    )
    token = login_response.json()["access_token"]

    response = client.get(
        "/api/v1/admin/snippet-submissions",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 403
