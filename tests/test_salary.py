
import unittest
from decimal import Decimal

from payroll.employee import Employee
from payroll.salary import (
    calculate_gross_salary,
    calculate_net_salary,
    calculate_total_payroll
)


class TestSalary(unittest.TestCase):

    def setUp(self):

        self.employee = Employee(
            employee_id="EMP001",
            name="Rahim Ahmed",
            designation="Accountant",
            basic_salary="20000",
            house_allowance="5000",
            medical_allowance="1500",
            transport_allowance="1000",
            bonus="2000",
            deductions="1500"
        )

    def test_gross_salary(self):

        self.assertEqual(
            calculate_gross_salary(self.employee),
            Decimal("29500")
        )

    def test_net_salary(self):

        self.assertEqual(
            calculate_net_salary(self.employee),
            Decimal("28000")
        )

    def test_payroll_summary(self):

        result = calculate_total_payroll(
            [self.employee]
        )

        self.assertEqual(result["employee_count"], 1)

        self.assertEqual(
            result["total_gross"],
            Decimal("29500")
        )

        self.assertEqual(
            result["total_net"],
            Decimal("28000")
        )


if __name__ == "__main__":
    unittest.main()
