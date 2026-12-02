from datetime import datetime, date


class AttendanceService:
    """Attendance domain service. Public methods form the service surface."""

    def __init__(self):
        self._records = []

    def mark_attendance(self, employee_id: int, status: str = "Present") -> dict:
        status = status.strip().title()
        if status not in ("Present", "Absent", "Leave"):
            raise ValueError("Status must be Present, Absent or Leave")
        today = date.today().isoformat()
        existing = next(
            (r for r in self._records
             if r["employee_id"] == employee_id and r["date"] == today), None
        )
        if existing:
            existing["status"] = status
            return existing
        record = {
            "employee_id": employee_id,
            "date": today,
            "status": status,
            "marked_at": datetime.now().isoformat(timespec="seconds")
        }
        self._records.append(record)
        return record

    def list_attendance(self) -> list:
        return list(reversed(self._records))
