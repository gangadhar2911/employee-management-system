from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_inventory_summary():

    response = client.get(
        "/reports/inventory/summary"
    )

    assert response.status_code == 200