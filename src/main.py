from pathlib import Path

from src.employees import (
    load_employees,
    validate_employees,
    summarize_employees,
)


def main():

    project_root = Path(__file__).resolve().parent.parent
    csv_file = project_root / "data" / "employees_sample.csv"

    print("=" * 45)
    print("IT OPERATIONS TOOLKIT")
    print("EMPLOYEE MANAGEMENT MODULE")
    print("=" * 45)

    try:
        employees = load_employees(csv_file)

    except FileNotFoundError:
        print("ERROR: Employee CSV file not found.")
        return

    errors = validate_employees(employees)

    if errors:
        print("\nVALIDATION ERRORS:")

        for error in errors:
            print(f"- {error}")

        return

    summary = summarize_employees(employees)

    print("\nEMPLOYEE REPORT")
    print("-" * 45)
    print(f"Total employees:    {summary['total']}")
    print(f"Active employees:   {summary['active']}")
    print(f"Inactive employees: {summary['inactive']}")

    print("\nValidation completed successfully.")


if __name__ == "__main__":
    main()