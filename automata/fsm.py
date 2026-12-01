
"""
Accounts Department Employee Payroll Management System

Module: fsm.py
Purpose: Implement a deterministic finite state machine
         for controlling payroll application workflows.
"""

from automata.states import PayrollState, InputSymbol


class PayrollFSM:

    def __init__(self):

        self.initial_state = PayrollState.START

        self.accepting_states = {
            PayrollState.EXIT
        }

        self.current_state = self.initial_state

        self.transition_table = self._build_transition_table()

        self.transition_history = []

    def _build_transition_table(self):

        transitions = {

            # Application initialization
            (PayrollState.START, InputSymbol.INIT):
                PayrollState.MENU,

            # Main menu operations
            (PayrollState.MENU, InputSymbol.ADD):
                PayrollState.ADD_EMPLOYEE,

            (PayrollState.MENU, InputSymbol.VIEW):
                PayrollState.VIEW_EMPLOYEES,

            (PayrollState.MENU, InputSymbol.SEARCH):
                PayrollState.SEARCH_EMPLOYEE,

            (PayrollState.MENU, InputSymbol.SUMMARY):
                PayrollState.PAYROLL_SUMMARY,

            (PayrollState.MENU, InputSymbol.EXIT):
                PayrollState.EXIT,

            # Employee registration
            (PayrollState.ADD_EMPLOYEE, InputSymbol.SUBMIT_VALID):
                PayrollState.VALIDATE_EMPLOYEE,

            (PayrollState.ADD_EMPLOYEE, InputSymbol.SUBMIT_INVALID):
                PayrollState.ADD_EMPLOYEE,

            # Employee validation
            (PayrollState.VALIDATE_EMPLOYEE, InputSymbol.VALIDATION_OK):
                PayrollState.CALCULATE_SALARY,

            (PayrollState.VALIDATE_EMPLOYEE, InputSymbol.VALIDATION_FAILED):
                PayrollState.ADD_EMPLOYEE,

            # Salary calculation
            (PayrollState.CALCULATE_SALARY, InputSymbol.CALCULATION_DONE):
                PayrollState.SAVE_EMPLOYEE,

            # Employee storage
            (PayrollState.SAVE_EMPLOYEE, InputSymbol.SAVE_SUCCESS):
                PayrollState.MENU,

            (PayrollState.SAVE_EMPLOYEE, InputSymbol.SAVE_FAILURE):
                PayrollState.ERROR,

            # View employees
            (PayrollState.VIEW_EMPLOYEES, InputSymbol.OPERATION_DONE):
                PayrollState.MENU,

            # Search employee
            (PayrollState.SEARCH_EMPLOYEE, InputSymbol.OPERATION_DONE):
                PayrollState.MENU,

            # Payroll summary
            (PayrollState.PAYROLL_SUMMARY, InputSymbol.OPERATION_DONE):
                PayrollState.MENU,

            # Error recovery
            (PayrollState.ERROR, InputSymbol.RESET):
                PayrollState.MENU
        }

        return transitions

    def transition(self, symbol):

        if not isinstance(symbol, InputSymbol):

            raise ValueError(
                "Input must be a valid InputSymbol."
            )

        previous_state = self.current_state

        # EXIT is an absorbing accepting state.
        if previous_state == PayrollState.EXIT:

            next_state = PayrollState.EXIT

        # ERROR can recover only through RESET.
        elif previous_state == PayrollState.ERROR:

            next_state = self.transition_table.get(
                (previous_state, symbol),
                PayrollState.ERROR
            )

        else:

            # Unspecified transitions lead to ERROR.
            next_state = self.transition_table.get(
                (previous_state, symbol),
                PayrollState.ERROR
            )

        self.current_state = next_state

        self.transition_history.append({
            "from": previous_state,
            "input": symbol,
            "to": next_state
        })

        return next_state

    def is_accepting(self):

        return self.current_state in self.accepting_states

    def reset(self):

        self.current_state = self.initial_state

        self.transition_history.clear()

    def get_current_state(self):

        return self.current_state

    def get_transition_history(self):

        return list(self.transition_history)

    def get_transition_table(self):

        return dict(self.transition_table)
