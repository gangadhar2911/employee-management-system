from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_register():

    response = client.post(
        "/auth/register",
        json={
            "full_name": "Test User",
            "email": "test@test.com",
            "password": "123456",
            "role_id": 1
        }
    )

    assert response.status_code in [200, 201]


def test_login():

    response = client.post(
        "/auth/login",
        json={
            "email": "test@test.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200