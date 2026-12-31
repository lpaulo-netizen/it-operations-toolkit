import csv
from pathlib import Path


def load_employees(csv_path: Path) -> list[dict]:
    """Load employee records from a CSV file."""

    with open(csv_path, mode="r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        return [
            {
                key: (value or "").strip()
                for key, value in row.items()
            }
            for row in reader
        ]


def validate_employees(employees: list[dict]) -> list[str]:
    """Validate employee records and identify errors."""

    errors = []
    seen_ids = set()
    seen_emails = set()

    required_fields = [
        "employee_id",
        "full_name",
        "email",
        "department",
        "status",
    ]

    for row_number, employee in enumerate(employees, start=2):

        for field in required_fields:
            if not employee.get(field):
                errors.append(
                    f"Row {row_number}: Missing field '{field}'"
                )

        employee_id = employee.get("employee_id", "")
        email = employee.get("email", "").lower()
        status = employee.get("status", "").lower()

        if employee_id and employee_id in seen_ids:
            errors.append(
                f"Row {row_number}: Duplicate employee ID"
            )

        if email and email in seen_emails:
            errors.append(
                f"Row {row_number}: Duplicate email"
            )

        if employee_id:
            seen_ids.add(employee_id)

        if email:
            seen_emails.add(email)

        if status and status not in ["active", "inactive"]:
            errors.append(
                f"Row {row_number}: Invalid status '{status}'"
            )

        if email and ("@" not in email or "." not in email.split("@")[-1]):
            errors.append(
                f"Row {row_number}: Invalid email"
            )

    return errors


def summarize_employees(employees: list[dict]) -> dict:
    """Generate an employee summary."""

    active = sum(
        1 for employee in employees
        if employee.get("status", "").lower() == "active"
    )

    inactive = sum(
        1 for employee in employees
        if employee.get("status", "").lower() == "inactive"
    )

    return {
        "total": len(employees),
        "active": active,
        "inactive": inactive,
    }