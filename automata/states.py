
"""
Accounts Department Employee Payroll Management System

Module: states.py
Purpose: Define FSM states and input symbols.
"""

from enum import Enum, auto


class PayrollState(Enum):

    START = auto()
    MENU = auto()

    ADD_EMPLOYEE = auto()
    VALIDATE_EMPLOYEE = auto()
    CALCULATE_SALARY = auto()
    SAVE_EMPLOYEE = auto()

    VIEW_EMPLOYEES = auto()
    SEARCH_EMPLOYEE = auto()
    PAYROLL_SUMMARY = auto()

    ERROR = auto()
    EXIT = auto()


class InputSymbol(Enum):

    INIT = auto()

    ADD = auto()
    VIEW = auto()
    SEARCH = auto()
    SUMMARY = auto()
    EXIT = auto()

    SUBMIT_VALID = auto()
    SUBMIT_INVALID = auto()

    VALIDATION_OK = auto()
    VALIDATION_FAILED = auto()

    CALCULATION_DONE = auto()

    SAVE_SUCCESS = auto()
    SAVE_FAILURE = auto()

    OPERATION_DONE = auto()

    RESET = auto()
