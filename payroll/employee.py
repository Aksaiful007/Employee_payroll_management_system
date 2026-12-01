
"""
Accounts Department Employee Payroll Management System

Module: employee.py
Purpose: Define and validate employee information.
"""

from dataclasses import dataclass
from decimal import Decimal, InvalidOperation


@dataclass
class Employee:

    employee_id: str
    name: str
    designation: str

    basic_salary: Decimal
    house_allowance: Decimal
    medical_allowance: Decimal
    transport_allowance: Decimal
    bonus: Decimal
    deductions: Decimal

    def __post_init__(self):

        # Normalize employee information
        self.employee_id = self.employee_id.strip()
        self.name = self.name.strip()
        self.designation = self.designation.strip()

        # Validate required information
        if not self.employee_id:
            raise ValueError("Employee ID cannot be empty.")

        if not self.name:
            raise ValueError("Employee name cannot be empty.")

        if not self.designation:
            raise ValueError("Designation cannot be empty.")

        # Convert salary components to Decimal
        salary_fields = [
            "basic_salary",
            "house_allowance",
            "medical_allowance",
            "transport_allowance",
            "bonus",
            "deductions"
        ]

        for field in salary_fields:

            try:
                value = Decimal(str(getattr(self, field)))

            except (InvalidOperation, ValueError):
                raise ValueError(
                    f"{field} must contain a valid number."
                )

            if not value.is_finite():
                raise ValueError(
                    f"{field} must be a finite number."
                )

            if value < 0:
                raise ValueError(
                    f"{field} cannot be negative."
                )

            setattr(self, field, value)

        # Validate deductions
        if self.deductions > self.gross_salary:
            raise ValueError(
                "Deductions cannot exceed gross salary."
            )

    @property
    def gross_salary(self):

        return (
            self.basic_salary
            + self.house_allowance
            + self.medical_allowance
            + self.transport_allowance
            + self.bonus
        )

    @property
    def net_salary(self):

        return self.gross_salary - self.deductions
