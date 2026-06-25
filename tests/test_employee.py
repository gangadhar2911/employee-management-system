from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_employees():

    response = client.get(
        "/employees/"
    )

    assert response.status_code == 200


def test_search_employee():

    response = client.get(
        "/employees/search/?search=test"
    )

    assert response.status_code == 200