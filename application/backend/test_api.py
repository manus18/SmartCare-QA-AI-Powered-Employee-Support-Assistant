
import unittest
from fastapi.testclient import TestClient
from main import app, employees, leave_requests


class SmartCareAPITests(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

        # Reset test data before each test
        employees[0]["annual_leaves"] = 20
        employees[1]["annual_leaves"] = 15
        employees[2]["annual_leaves"] = 18
        leave_requests.clear()

    def test_get_all_employees(self):
        response = self.client.get("/employees")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.json()), 3)

    def test_get_employee(self):
        response = self.client.get("/employees/EMP001")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Ananya")

    def test_invalid_employee(self):
        response = self.client.get("/employees/EMP999")
        self.assertEqual(response.status_code, 404)

    def test_leave_balance(self):
        response = self.client.get(
            "/employees/EMP001/leave-balance"
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["annual_leave_balance"], 20
        )

    def test_apply_leave(self):
        response = self.client.post(
            "/leave-requests",
            json={
                "employee_id": "EMP001",
                "leave_type": "Annual",
                "days": 2
            }
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()["remaining_leaves"], 18
        )

    def test_invalid_leave(self):
        response = self.client.post(
            "/leave-requests",
            json={
                "employee_id": "EMP001",
                "leave_type": "Annual",
                "days": 0
            }
        )
        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main(verbosity=2)
