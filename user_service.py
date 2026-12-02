class UserService:
    """User/employee domain service. Public methods form the service surface."""

    def __init__(self):
        self._users = {}
        self._next_id = 1

    def add_employee(self, name: str, email: str, department: str) -> dict:
        if not name.strip() or not email.strip():
            raise ValueError("Name and email are required")
        if any(u["email"].lower() == email.lower() for u in self._users.values()):
            raise ValueError("An employee with this email already exists")
        employee = {
            "id": self._next_id,
            "name": name.strip(),
            "email": email.strip(),
            "department": department.strip() or "General"
        }
        self._users[self._next_id] = employee
        self._next_id += 1
        return employee

    def list_employees(self) -> list:
        return list(self._users.values())

    def get_employee(self, employee_id: int):
        return self._users.get(employee_id)
