from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from services.user_service import UserService
from services.attendance_service import AttendanceService

app = FastAPI(title="Smart Employee Management System", version="1.0")
users = UserService()
attendance = AttendanceService()

app.mount("/static", StaticFiles(directory="static"), name="static")


class EmployeeInput(BaseModel):
    name: str
    email: str
    department: str = "General"


class AttendanceInput(BaseModel):
    employee_id: int
    status: str = "Present"


@app.get("/", response_class=HTMLResponse)
def home():
    with open("static/index.html", encoding="utf-8") as f:
        return f.read()


@app.get("/api/employees")
def list_employees():
    return users.list_employees()


@app.post("/api/employees")
def add_employee(payload: EmployeeInput):
    try:
        employee = users.add_employee(payload.name, payload.email, payload.department)
        return employee
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.post("/api/attendance")
def mark_attendance(payload: AttendanceInput):
    if not users.get_employee(payload.employee_id):
        raise HTTPException(status_code=404, detail="Employee not found")
    try:
        # Local demo: AttendanceService is called directly.
        # Replace this call with the generated Graft method after GraftCode setup.
        return attendance.mark_attendance(payload.employee_id, payload.status)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


@app.get("/api/attendance")
def list_attendance():
    return attendance.list_attendance()
