
import unittest

from automata.fsm import PayrollFSM

from automata.states import (
    PayrollState,
    InputSymbol
)


class TestPayrollFSM(unittest.TestCase):

    def setUp(self):

        self.fsm = PayrollFSM()

    def test_initial_state(self):

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.START
        )

    def test_initialization(self):

        result = self.fsm.transition(InputSymbol.INIT)

        self.assertEqual(result, PayrollState.MENU)

    def test_add_employee_transition(self):

        self.fsm.transition(InputSymbol.INIT)

        result = self.fsm.transition(InputSymbol.ADD)

        self.assertEqual(
            result,
            PayrollState.ADD_EMPLOYEE
        )

    def test_employee_registration_workflow(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.ADD)

        self.fsm.transition(InputSymbol.SUBMIT_VALID)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.VALIDATE_EMPLOYEE
        )

        self.fsm.transition(InputSymbol.VALIDATION_OK)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.CALCULATE_SALARY
        )

        self.fsm.transition(InputSymbol.CALCULATION_DONE)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.SAVE_EMPLOYEE
        )

        self.fsm.transition(InputSymbol.SAVE_SUCCESS)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.MENU
        )

    def test_invalid_employee_validation(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.ADD)

        self.fsm.transition(InputSymbol.SUBMIT_VALID)

        self.fsm.transition(InputSymbol.VALIDATION_FAILED)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.ADD_EMPLOYEE
        )

    def test_invalid_transition(self):

        self.fsm.transition(InputSymbol.INIT)

        result = self.fsm.transition(
            InputSymbol.VALIDATION_OK
        )

        self.assertEqual(result, PayrollState.ERROR)

    def test_error_recovery(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.VALIDATION_OK)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.ERROR
        )

        self.fsm.transition(InputSymbol.RESET)

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.MENU
        )

    def test_exit_accepting_state(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.EXIT)

        self.assertTrue(self.fsm.is_accepting())

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.EXIT
        )

    def test_exit_is_absorbing(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.EXIT)

        result = self.fsm.transition(InputSymbol.ADD)

        self.assertEqual(result, PayrollState.EXIT)

    def test_all_state_input_pairs_have_defined_results(self):

        # The FSM must define exactly one result
        # for every state and input-symbol pair.

        states = list(PayrollState)
        symbols = list(InputSymbol)

        for state in states:

            for symbol in symbols:

                test_fsm = PayrollFSM()

                test_fsm.current_state = state

                result = test_fsm.transition(symbol)

                self.assertIsInstance(
                    result,
                    PayrollState
                )

    def test_invalid_symbol_type(self):

        with self.assertRaises(ValueError):

            self.fsm.transition("ADD")

    def test_transition_history(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.ADD)

        history = self.fsm.get_transition_history()

        self.assertEqual(len(history), 2)

        self.assertEqual(
            history[0]["from"],
            PayrollState.START
        )

        self.assertEqual(
            history[0]["to"],
            PayrollState.MENU
        )

    def test_reset_machine(self):

        self.fsm.transition(InputSymbol.INIT)

        self.fsm.transition(InputSymbol.ADD)

        self.fsm.reset()

        self.assertEqual(
            self.fsm.get_current_state(),
            PayrollState.START
        )

        self.assertEqual(
            len(self.fsm.get_transition_history()),
            0
        )


if __name__ == "__main__":

    unittest.main()
