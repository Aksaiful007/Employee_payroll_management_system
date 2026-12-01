
"""
Accounts Department Employee Payroll Management System

Module: manager.py
Purpose: Coordinate employee and payroll operations
         using the custom Payroll Calculation Language.
"""

from decimal import Decimal

from payroll.storage import PayrollStorage
from payroll.rule_engine import PayrollRuleEngine


class PayrollManager:

    def __init__(self, storage=None, rule_engine=None):

        self.storage = storage or PayrollStorage()

        self.rule_engine = (
            rule_engine or PayrollRuleEngine()
        )

        self.employees = self.storage.load_employees()

    def add_employee(self, employee):

        for existing in self.employees:

            if (
                existing.employee_id.casefold()
                == employee.employee_id.casefold()
            ):

                raise ValueError(
                    "An employee with this ID already exists."
                )

        # Validate the employee against the active payroll rules
        # before saving the record.
        self.rule_engine.calculate(employee)

        self.employees.append(employee)

        self.storage.save_employees(self.employees)

    def get_all_employees(self):

        return list(self.employees)

    def find_employee(self, employee_id):

        employee_id = employee_id.strip().casefold()

        for employee in self.employees:

            if employee.employee_id.casefold() == employee_id:

                return employee

        return None

    def get_salary_details(self, employee_id):

        employee = self.find_employee(employee_id)

        if employee is None:
            return None

        details = self.rule_engine.calculate(employee)

        return {
            "employee": employee,
            "gross_salary": details["gross_salary"],
            "deductions": details["deductions"],
            "net_salary": details["net_salary"]
        }

    def get_payroll_summary(self):

        total_gross = Decimal("0")

        total_deductions = Decimal("0")

        total_net = Decimal("0")

        for employee in self.employees:

            details = self.rule_engine.calculate(employee)

            total_gross += details["gross_salary"]

            total_deductions += details["deductions"]

            total_net += details["net_salary"]

        return {

            "employee_count": len(self.employees),

            "total_gross": total_gross,

            "total_deductions": total_deductions,

            "total_net": total_net
        }

    def get_employee_count(self):

        return len(self.employees)

    def reload_payroll_rules(self):

        return self.rule_engine.reload_rules()
