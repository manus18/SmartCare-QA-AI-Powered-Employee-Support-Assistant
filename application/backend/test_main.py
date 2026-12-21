
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_get_all_employees():
    response = client.get("/employees")

    assert response.status_code == 200
    assert len(response.json()) == 3


def test_get_employee_by_id():
    response = client.get("/employees/EMP001")

    assert response.status_code == 200
    assert response.json()["name"] == "Ananya"


def test_invalid_employee():
    response = client.get("/employees/EMP999")

    assert response.status_code == 404


def test_leave_balance():
    response = client.get(
        "/employees/EMP001/leave-balance"
    )

    assert response.status_code == 200
    assert response.json()["annual_leave_balance"] == 20


def test_apply_leave():
    response = client.post(
        "/leave-requests",
        json={
            "employee_id": "EMP001",
            "leave_type": "Annual",
            "days": 2
        }
    )

    assert response.status_code == 200
    assert response.json()["remaining_leaves"] == 18


def test_invalid_leave_days():
    response = client.post(
        "/leave-requests",
        json={
            "employee_id": "EMP001",
            "leave_type": "Annual",
            "days": 0
        }
    )

    assert response.status_code == 400
