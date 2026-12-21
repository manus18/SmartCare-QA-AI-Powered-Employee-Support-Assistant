
from fastapi import FastAPI, HTTPException

app = FastAPI(title="SmartCare API")

# Temporary employee data
employees = [
    {
        "employee_id": "EMP001",
        "name": "Ananya",
        "department": "HR",
        "annual_leaves": 20,
        "sick_leaves": 10
    },
    {
        "employee_id": "EMP002",
        "name": "Rahul",
        "department": "IT",
        "annual_leaves": 15,
        "sick_leaves": 10
    },
    {
        "employee_id": "EMP003",
        "name": "Priya",
        "department": "Finance",
        "annual_leaves": 18,
        "sick_leaves": 10
    }
]

@app.get("/")
def home():
    return {"message": "Welcome to SmartCare AI Employee Support Assistant"}

@app.get("/health")
def health_check():
    return {"status": "Healthy"}

@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{employee_id}")
def get_employee(employee_id: str):
    for employee in employees:
        if employee["employee_id"] == employee_id:
            return employee

    raise HTTPException(status_code=404, detail="Employee not found")


from pydantic import BaseModel

# Temporary leave records
leave_requests = []

class LeaveRequest(BaseModel):
    employee_id: str
    leave_type: str
    days: int

@app.get("/employees/{employee_id}/leave-balance")
def get_leave_balance(employee_id: str):

    for employee in employees:
        if employee["employee_id"] == employee_id:
            return {
                "employee_id": employee_id,
                "annual_leave_balance": employee["annual_leaves"]
            }

    raise HTTPException(status_code=404, detail="Employee not found")


@app.post("/leave-requests")
def apply_leave(request: LeaveRequest):

    for employee in employees:

        if employee["employee_id"] == request.employee_id:

            if request.days <= 0:
                raise HTTPException(
                    status_code=400,
                    detail="Days must be greater than zero"
                )

            if request.leave_type == "Annual":
                balance_field = "annual_leaves"

            elif request.leave_type == "Sick":
                balance_field = "sick_leaves"

            else:
                raise HTTPException(
                    status_code=400,
                    detail="Invalid leave type"
                )

            if request.days > employee[balance_field]:
                raise HTTPException(
                    status_code=400,
                    detail="Insufficient leave balance"
                )

            employee[balance_field] -= request.days

            return {
                "message": "Leave applied successfully",
                "leave_type": request.leave_type,
                "remaining_leaves": employee[balance_field]
            }

    raise HTTPException(status_code=404, detail="Employee not found")

from pydantic import BaseModel

class ChatRequest(BaseModel):
    question: str

@app.post("/chat")
def hr_chat(request: ChatRequest):

    question = request.question.lower()

    if "wfh" in question:
        answer = "Employees can work from home 2 days per week."

    elif "annual leave" in question:
        answer = "Employees receive 20 annual leave days."

    elif "sick leave" in question:
        answer = "Employees receive 10 sick leave days."

    elif "office hours" in question or "working hours" in question:
        answer = "Office hours are 9 AM to 6 PM."

    else:
        answer = "Sorry, I don't have information about that."

    return {"answer": answer}