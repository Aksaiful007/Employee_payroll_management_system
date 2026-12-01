
"""
Integration tests for the Payroll Rule Engine.
"""

import unittest
import tempfile

from pathlib import Path
from decimal import Decimal

from payroll.employee import Employee
from payroll.storage import PayrollStorage
from payroll.manager import PayrollManager
from payroll.rule_engine import PayrollRuleEngine


DEFAULT_RULES = """
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS
NET = GROSS - DEDUCTIONS
"""


class TestPayrollRuleEngine(unittest.TestCase):

    def setUp(self):

        self.temp_directory = tempfile.TemporaryDirectory()

        self.root = Path(self.temp_directory.name)

        self.rules_path = self.root / "payroll_rules.pcl"

        self.csv_path = self.root / "employees.csv"

        self.rules_path.write_text(
            DEFAULT_RULES,
            encoding="utf-8"
        )

        self.employee = Employee(
            employee_id="EMP001",
            name="Rahim Ahmed",
            designation="Accountant",
            basic_salary=20000,
            house_allowance=5000,
            medical_allowance=1500,
            transport_allowance=1000,
            bonus=2000,
            deductions=1500
        )

    def tearDown(self):

        self.temp_directory.cleanup()

    def create_engine(self):

        return PayrollRuleEngine(self.rules_path)

    # --------------------------------
    # BASIC RULE ENGINE TESTS
    # --------------------------------

    def test_default_rule_calculation(self):

        engine = self.create_engine()

        result = engine.calculate(self.employee)

        self.assertEqual(
            result["gross_salary"],
            Decimal("29500")
        )

        self.assertEqual(
            result["net_salary"],
            Decimal("28000")
        )

    def test_custom_rule_calculation(self):

        custom_rules = """
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS + 100
NET = GROSS - DEDUCTIONS
"""

        self.rules_path.write_text(
            custom_rules,
            encoding="utf-8"
        )

        engine = self.create_engine()

        result = engine.calculate(self.employee)

        self.assertEqual(
            result["gross_salary"],
            Decimal("29600")
        )

        self.assertEqual(
            result["net_salary"],
            Decimal("28100")
        )

    def test_reload_rules(self):

        engine = self.create_engine()

        updated_rules = """
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS + 500
NET = GROSS - DEDUCTIONS
"""

        self.rules_path.write_text(
            updated_rules,
            encoding="utf-8"
        )

        engine.reload_rules()

        result = engine.calculate(self.employee)

        self.assertEqual(
            result["gross_salary"],
            Decimal("30000")
        )

    # --------------------------------
    # INVALID RULE TESTS
    # --------------------------------

    def test_invalid_rules_are_rejected(self):

        self.rules_path.write_text(
            """
GROSS = BASIC + UNKNOWN
NET = GROSS - DEDUCTIONS
""",
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):

            self.create_engine()

    def test_deductions_cannot_exceed_calculated_gross(self):

        rules = """
GROSS = BASIC - 19000
NET = GROSS - DEDUCTIONS
"""

        self.rules_path.write_text(
            rules,
            encoding="utf-8"
        )

        engine = self.create_engine()

        with self.assertRaises(ValueError):

            engine.calculate(self.employee)

    # --------------------------------
    # PAYROLL MANAGER INTEGRATION
    # --------------------------------

    def test_manager_uses_compiler_for_salary_details(self):

        storage = PayrollStorage(self.csv_path)

        engine = self.create_engine()

        manager = PayrollManager(
            storage=storage,
            rule_engine=engine
        )

        manager.add_employee(self.employee)

        details = manager.get_salary_details("EMP001")

        self.assertEqual(
            details["gross_salary"],
            Decimal("29500")
        )

        self.assertEqual(
            details["net_salary"],
            Decimal("28000")
        )

    def test_manager_uses_compiler_for_payroll_summary(self):

        storage = PayrollStorage(self.csv_path)

        engine = self.create_engine()

        manager = PayrollManager(
            storage=storage,
            rule_engine=engine
        )

        manager.add_employee(self.employee)

        summary = manager.get_payroll_summary()

        self.assertEqual(
            summary["employee_count"],
            1
        )

        self.assertEqual(
            summary["total_gross"],
            Decimal("29500")
        )

        self.assertEqual(
            summary["total_net"],
            Decimal("28000")
        )

    # --------------------------------
    # INVALID EMPLOYEE SAVE TEST
    # --------------------------------

    def test_invalid_salary_is_not_saved(self):

        rules = """
GROSS = BASIC - 19000
NET = GROSS - DEDUCTIONS
"""

        self.rules_path.write_text(
            rules,
            encoding="utf-8"
        )

        storage = PayrollStorage(self.csv_path)

        engine = self.create_engine()

        manager = PayrollManager(
            storage=storage,
            rule_engine=engine
        )

        # First verify that the rule engine rejects
        # the invalid calculated salary.
        with self.assertRaises(ValueError):

            engine.calculate(self.employee)

        # Now verify that the manager also rejects
        # the employee instead of saving the record.
        with self.assertRaises(ValueError):

            manager.add_employee(self.employee)

        self.assertEqual(
            manager.get_employee_count(),
            0
        )

        self.assertEqual(
            storage.load_employees(),
            []
        )


if __name__ == "__main__":

    unittest.main()
