import unittest

from src.employees import (
    validate_employees,
    summarize_employees,
)


class TestEmployeeManagement(unittest.TestCase):

    def setUp(self):
        self.employees = [
            {
                "employee_id": "EMP001",
                "full_name": "John Smith",
                "email": "john@example.com",
                "department": "IT",
                "status": "active",
            },
            {
                "employee_id": "EMP002",
                "full_name": "Maria Silva",
                "email": "maria@example.com",
                "department": "HR",
                "status": "inactive",
            },
        ]

    def test_valid_employees(self):
        errors = validate_employees(self.employees)
        self.assertEqual(errors, [])

    def test_employee_summary(self):
        summary = summarize_employees(self.employees)

        self.assertEqual(summary["total"], 2)
        self.assertEqual(summary["active"], 1)
        self.assertEqual(summary["inactive"], 1)

    def test_duplicate_employee_id(self):
        employees = self.employees + [self.employees[0]]

        errors = validate_employees(employees)

        self.assertTrue(
            any("Duplicate employee ID" in error for error in errors)
        )


if __name__ == "__main__":
    unittest.main()