
"""
Integration tests for the Payroll FSM Workflow.
"""

import unittest
import tempfile

from pathlib import Path

from payroll.employee import Employee
from payroll.storage import PayrollStorage
from payroll.manager import PayrollManager
from payroll.rule_engine import PayrollRuleEngine

from automata.workflow import PayrollWorkflow
from automata.states import PayrollState


DEFAULT_RULES = """
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS
NET = GROSS - DEDUCTIONS
"""


class TestPayrollWorkflow(unittest.TestCase):

    def setUp(self):

        self.temp_directory = tempfile.TemporaryDirectory()

        self.root = Path(self.temp_directory.name)

        self.rules_path = self.root / "payroll_rules.pcl"

        self.csv_path = self.root / "employees.csv"

        self.rules_path.write_text(
            DEFAULT_RULES,
            encoding="utf-8"
        )

        self.storage = PayrollStorage(self.csv_path)

        self.engine = PayrollRuleEngine(self.rules_path)

        self.manager = PayrollManager(
            storage=self.storage,
            rule_engine=self.engine
        )

        self.workflow = PayrollWorkflow(self.manager)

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

    def test_workflow_starts_at_menu(self):

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_add_employee_workflow(self):

        result = self.workflow.add_employee(self.employee)

        self.assertTrue(result)

        self.assertEqual(
            self.manager.get_employee_count(),
            1
        )

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_view_employees_workflow(self):

        self.workflow.add_employee(self.employee)

        employees = self.workflow.view_employees()

        self.assertEqual(len(employees), 1)

        self.assertEqual(
            employees[0].employee_id,
            "EMP001"
        )

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_search_employee_workflow(self):

        self.workflow.add_employee(self.employee)

        details = self.workflow.search_employee("EMP001")

        self.assertIsNotNone(details)

        self.assertEqual(
            details["net_salary"],
            28000
        )

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_search_nonexistent_employee(self):

        result = self.workflow.search_employee("UNKNOWN")

        self.assertIsNone(result)

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_payroll_summary_workflow(self):

        self.workflow.add_employee(self.employee)

        summary = self.workflow.get_payroll_summary()

        self.assertEqual(
            summary["employee_count"],
            1
        )

        self.assertEqual(
            summary["total_gross"],
            29500
        )

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_duplicate_employee_returns_to_menu(self):

        self.workflow.add_employee(self.employee)

        with self.assertRaises(ValueError):

            self.workflow.add_employee(self.employee)

        self.assertEqual(
            self.manager.get_employee_count(),
            1
        )

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

    def test_validation_failure_can_be_cancelled(self):

        invalid_rules = """
GROSS = BASIC - 19000
NET = GROSS - DEDUCTIONS
"""

        self.rules_path.write_text(
            invalid_rules,
            encoding="utf-8"
        )

        self.engine.reload_rules()

        with self.assertRaises(ValueError):

            self.workflow.add_employee(self.employee)

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.ADD_EMPLOYEE
        )

        self.workflow.cancel_add_employee()

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.MENU
        )

        self.assertEqual(
            self.manager.get_employee_count(),
            0
        )

    def test_exit_workflow(self):

        result = self.workflow.exit_application()

        self.assertTrue(result)

        self.assertEqual(
            self.workflow.get_current_state(),
            PayrollState.EXIT
        )


if __name__ == "__main__":

    unittest.main()
