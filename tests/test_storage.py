
import unittest

import tempfile

from pathlib import Path

from decimal import Decimal

from payroll.employee import Employee

from payroll.storage import PayrollStorage

from payroll.manager import PayrollManager


class TestPayrollStorage(unittest.TestCase):

    def setUp(self):

        self.temp_directory = tempfile.TemporaryDirectory()

        self.csv_path = (
            Path(self.temp_directory.name) / "employees.csv"
        )

        self.storage = PayrollStorage(self.csv_path)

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

    def tearDown(self):

        self.temp_directory.cleanup()

    def test_csv_file_creation(self):

        self.assertTrue(self.csv_path.exists())

    def test_save_and_load_employee(self):

        self.storage.save_employees([self.employee])

        loaded = self.storage.load_employees()

        self.assertEqual(len(loaded), 1)

        self.assertEqual(
            loaded[0].employee_id,
            "EMP001"
        )

        self.assertEqual(
            loaded[0].gross_salary,
            Decimal("29500")
        )

        self.assertEqual(
            loaded[0].net_salary,
            Decimal("28000")
        )

    def test_empty_storage(self):

        employees = self.storage.load_employees()

        self.assertEqual(employees, [])

    def test_manager_add_employee(self):

        manager = PayrollManager(self.storage)

        manager.add_employee(self.employee)

        self.assertEqual(
            manager.get_employee_count(),
            1
        )

    def test_duplicate_employee(self):

        manager = PayrollManager(self.storage)

        manager.add_employee(self.employee)

        duplicate = Employee(
            employee_id="emp001",
            name="Karim Hasan",
            designation="Manager",
            basic_salary="30000",
            house_allowance="5000",
            medical_allowance="1000",
            transport_allowance="1000",
            bonus="1000",
            deductions="1000"
        )

        with self.assertRaises(ValueError):

            manager.add_employee(duplicate)

    def test_find_employee(self):

        manager = PayrollManager(self.storage)

        manager.add_employee(self.employee)

        result = manager.find_employee("EMP001")

        self.assertIsNotNone(result)

        self.assertEqual(result.name, "Rahim Ahmed")

    def test_find_nonexistent_employee(self):

        manager = PayrollManager(self.storage)

        result = manager.find_employee("EMP999")

        self.assertIsNone(result)

    def test_payroll_summary(self):

        manager = PayrollManager(self.storage)

        manager.add_employee(self.employee)

        summary = manager.get_payroll_summary()

        self.assertEqual(summary["employee_count"], 1)

        self.assertEqual(
            summary["total_gross"],
            Decimal("29500")
        )

        self.assertEqual(
            summary["total_net"],
            Decimal("28000")
        )


if __name__ == "__main__":

    unittest.main()
