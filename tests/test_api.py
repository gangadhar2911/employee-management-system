from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


# ==========================================
# AUTH MODULE
# ==========================================

def test_register():

    response = client.post(
        "/auth/register",
        json={
            "full_name": "API Test User",
            "email": "apitest@test.com",
            "password": "123456",
            "role_id": 1
        }
    )

    assert response.status_code in [200, 201]


def test_login():

    response = client.post(
        "/auth/login",
        json={
            "email": "apitest@test.com",
            "password": "123456"
        }
    )

    assert response.status_code == 200


# ==========================================
# EMPLOYEE MODULE
# ==========================================

def test_get_employees():

    response = client.get(
        "/employees/"
    )

    assert response.status_code == 200


# ==========================================
# ATTENDANCE MODULE
# ==========================================

def test_attendance_report():

    response = client.get(
        "/reports/attendance/summary"
    )

    assert response.status_code == 200


# ==========================================
# LEAVE MODULE
# ==========================================

def test_leave_report():

    response = client.get(
        "/reports/leave/summary"
    )

    assert response.status_code == 200


# ==========================================
# INVENTORY MODULE
# ==========================================

def test_inventory_report():

    response = client.get(
        "/reports/inventory/summary"
    )

    assert response.status_code == 200


# ==========================================
# DASHBOARD
# ==========================================

def test_dashboard():

    response = client.get(
        "/reports/dashboard"
    )

    assert response.status_code == 200