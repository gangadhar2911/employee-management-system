from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_leave_list():

    response = client.get(
        "/leave/"
    )

    assert response.status_code == 200