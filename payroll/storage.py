
"""
Accounts Department Employee Payroll Management System

Module: storage.py
Purpose: Handle employee data persistence using CSV.
"""

import csv

from pathlib import Path

from payroll.employee import Employee


class PayrollStorage:

    FIELDS = [
        "employee_id",
        "name",
        "designation",
        "basic_salary",
        "house_allowance",
        "medical_allowance",
        "transport_allowance",
        "bonus",
        "deductions"
    ]

    def __init__(self, file_path=None):

        if file_path is None:

            project_root = Path(__file__).resolve().parent.parent

            file_path = project_root / "data" / "employees.csv"

        self.path = Path(file_path)

        self._initialize_storage()

    def _initialize_storage(self):

        # Create parent directory if necessary
        self.path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Create CSV file with headers if missing
        if not self.path.exists():

            with self.path.open(
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.DictWriter(
                    file,
                    fieldnames=self.FIELDS
                )

                writer.writeheader()

    def load_employees(self):

        employees = []

        with self.path.open(
            "r",
            newline="",
            encoding="utf-8"
        ) as file:

            reader = csv.DictReader(file)

            if reader.fieldnames != self.FIELDS:
                raise ValueError(
                    "Invalid employee CSV structure."
                )

            for row_number, row in enumerate(reader, start=2):

                try:

                    employee = Employee(
                        employee_id=row["employee_id"],
                        name=row["name"],
                        designation=row["designation"],
                        basic_salary=row["basic_salary"],
                        house_allowance=row["house_allowance"],
                        medical_allowance=row["medical_allowance"],
                        transport_allowance=row["transport_allowance"],
                        bonus=row["bonus"],
                        deductions=row["deductions"]
                    )

                    employees.append(employee)

                except (ValueError, KeyError, TypeError) as error:

                    raise ValueError(
                        f"Invalid employee data at CSV row "
                        f"{row_number}: {error}"
                    ) from error

        # Prevent duplicate IDs in existing storage
        employee_ids = [
            employee.employee_id.casefold()
            for employee in employees
        ]

        if len(employee_ids) != len(set(employee_ids)):
            raise ValueError(
                "Duplicate employee IDs found in CSV storage."
            )

        return employees

    def save_employees(self, employees):

        # Validate records before writing
        employee_ids = [
            employee.employee_id.casefold()
            for employee in employees
        ]

        if len(employee_ids) != len(set(employee_ids)):
            raise ValueError(
                "Cannot save duplicate employee IDs."
            )

        with self.path.open(
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=self.FIELDS
            )

            writer.writeheader()

            for employee in employees:

                writer.writerow({

                    "employee_id": employee.employee_id,
                    "name": employee.name,
                    "designation": employee.designation,

                    "basic_salary": str(employee.basic_salary),
                    "house_allowance": str(employee.house_allowance),
                    "medical_allowance": str(employee.medical_allowance),
                    "transport_allowance": str(employee.transport_allowance),
                    "bonus": str(employee.bonus),
                    "deductions": str(employee.deductions)

                })
