
"""
Accounts Department Employee Payroll Management System

Module: salary.py
Purpose: Handle payroll calculations.
"""

from decimal import Decimal


def calculate_gross_salary(employee):

    return (
        employee.basic_salary
        + employee.house_allowance
        + employee.medical_allowance
        + employee.transport_allowance
        + employee.bonus
    )


def calculate_net_salary(employee):

    gross = calculate_gross_salary(employee)

    return gross - employee.deductions


def calculate_total_payroll(employees):

    total_gross = Decimal("0")
    total_deductions = Decimal("0")
    total_net = Decimal("0")

    for employee in employees:

        total_gross += calculate_gross_salary(employee)

        total_deductions += employee.deductions

        total_net += calculate_net_salary(employee)

    return {
        "employee_count": len(employees),
        "total_gross": total_gross,
        "total_deductions": total_deductions,
        "total_net": total_net
    }
