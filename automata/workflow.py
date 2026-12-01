
"""
Accounts Department Employee Payroll Management System

Module: workflow.py
Purpose: Integrate the Payroll FSM with actual payroll operations.
"""

from automata.fsm import PayrollFSM
from automata.states import PayrollState, InputSymbol


class PayrollWorkflow:

    def __init__(self, manager, fsm=None):

        self.manager = manager

        self.fsm = fsm or PayrollFSM()

        # Initialize the application workflow.
        if self.fsm.get_current_state() == PayrollState.START:
            self.fsm.transition(InputSymbol.INIT)

    def _require_menu(self):

        if self.fsm.get_current_state() != PayrollState.MENU:

            raise RuntimeError(
                "This operation is not available in the current state."
            )

    def add_employee(self, employee):

        current_state = self.fsm.get_current_state()

        # Allow a retry if the previous validation failed.
        if current_state == PayrollState.MENU:

            self.fsm.transition(InputSymbol.ADD)

        elif current_state != PayrollState.ADD_EMPLOYEE:

            raise RuntimeError(
                "Employee registration is not available now."
            )

        self.fsm.transition(InputSymbol.SUBMIT_VALID)

        # Validate the employee using the active payroll rules.
        try:

            self.manager.rule_engine.calculate(employee)

        except Exception:

            self.fsm.transition(InputSymbol.VALIDATION_FAILED)

            raise

        self.fsm.transition(InputSymbol.VALIDATION_OK)

        self.fsm.transition(InputSymbol.CALCULATION_DONE)

        # Save the employee through the payroll manager.
        try:

            self.manager.add_employee(employee)

        except Exception:

            self.fsm.transition(InputSymbol.SAVE_FAILURE)

            # Recover the application to its menu state.
            self.fsm.transition(InputSymbol.RESET)

            raise

        self.fsm.transition(InputSymbol.SAVE_SUCCESS)

        return True

    def cancel_add_employee(self):

        if self.fsm.get_current_state() not in (
            PayrollState.ADD_EMPLOYEE,
            PayrollState.VALIDATE_EMPLOYEE
        ):

            raise RuntimeError(
                "There is no active employee registration to cancel."
            )

        # Start a fresh workflow at the menu.
        self.fsm.reset()
        self.fsm.transition(InputSymbol.INIT)

        return True

    def view_employees(self):

        self._require_menu()

        self.fsm.transition(InputSymbol.VIEW)

        try:

            return self.manager.get_all_employees()

        finally:

            self.fsm.transition(InputSymbol.OPERATION_DONE)

    def search_employee(self, employee_id):

        self._require_menu()

        self.fsm.transition(InputSymbol.SEARCH)

        try:

            return self.manager.get_salary_details(employee_id)

        finally:

            self.fsm.transition(InputSymbol.OPERATION_DONE)

    def get_payroll_summary(self):

        self._require_menu()

        self.fsm.transition(InputSymbol.SUMMARY)

        try:

            return self.manager.get_payroll_summary()

        finally:

            self.fsm.transition(InputSymbol.OPERATION_DONE)

    def exit_application(self):

        self._require_menu()

        self.fsm.transition(InputSymbol.EXIT)

        return self.fsm.is_accepting()

    def get_current_state(self):

        return self.fsm.get_current_state()

    def get_transition_history(self):

        return self.fsm.get_transition_history()

    def get_transition_table(self):

        return self.fsm.get_transition_table()
