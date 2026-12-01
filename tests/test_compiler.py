
"""
Tests for the Payroll Calculation Language compiler.
"""

import unittest
from decimal import Decimal

from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from compiler.interpreter import PayrollInterpreter


DEFAULT_RULES = """
GROSS = BASIC + HOUSE + MEDICAL + TRANSPORT + BONUS
NET = GROSS - DEDUCTIONS
"""


class TestPayrollCompiler(unittest.TestCase):

    def setUp(self):

        self.variables = {
            "BASIC": Decimal("20000"),
            "HOUSE": Decimal("5000"),
            "MEDICAL": Decimal("1500"),
            "TRANSPORT": Decimal("1000"),
            "BONUS": Decimal("2000"),
            "DEDUCTIONS": Decimal("1500")
        }

    def compile_program(self, source=DEFAULT_RULES):

        tokens = Lexer(source).tokenize()

        return Parser(tokens).parse()

    # -------------------------
    # LEXER TESTS
    # -------------------------

    def test_lexer_identifies_variables(self):

        tokens = Lexer("GROSS = BASIC").tokenize()

        self.assertEqual(
            tokens[0].value,
            "GROSS"
        )

        self.assertEqual(
            tokens[0].token_type.name,
            "IDENTIFIER"
        )

    def test_lexer_identifies_numbers(self):

        tokens = Lexer("GROSS = 2500.50").tokenize()

        self.assertEqual(
            tokens[2].value,
            "2500.50"
        )

    def test_lexer_identifies_operators(self):

        tokens = Lexer("A = B + C * D").tokenize()

        operator_names = [
            token.token_type.name
            for token in tokens
            if token.token_type.name in (
                "PLUS",
                "MULTIPLY"
            )
        ]

        self.assertEqual(
            operator_names,
            ["PLUS", "MULTIPLY"]
        )

    def test_lexer_ignores_comments(self):

        tokens = Lexer(
            "GROSS = BASIC # This is a comment"
        ).tokenize()

        values = [
            token.value
            for token in tokens
        ]

        self.assertNotIn("#", values)
        self.assertNotIn("This", values)

    def test_lexer_rejects_invalid_character(self):

        with self.assertRaises(SyntaxError):

            Lexer("GROSS = BASIC @ 500").tokenize()

    # -------------------------
    # PARSER TESTS
    # -------------------------

    def test_parser_creates_program(self):

        program = self.compile_program()

        self.assertEqual(
            len(program.statements),
            2
        )

    def test_parser_rejects_missing_equals(self):

        source = """
GROSS BASIC + HOUSE
NET = GROSS - DEDUCTIONS
"""

        with self.assertRaises(SyntaxError):
            self.compile_program(source)

    def test_parser_supports_parentheses(self):

        source = """
GROSS = (BASIC + HOUSE) * 2
NET = GROSS - DEDUCTIONS
"""

        program = self.compile_program(source)

        self.assertEqual(
            len(program.statements),
            2
        )

    # -------------------------
    # SEMANTIC TESTS
    # -------------------------

    def test_semantic_analysis_accepts_valid_rules(self):

        program = self.compile_program()

        analyzer = SemanticAnalyzer()

        self.assertTrue(
            analyzer.validate(program)
        )

    def test_semantic_rejects_undefined_variable(self):

        source = """
GROSS = BASIC + UNKNOWN
NET = GROSS - DEDUCTIONS
"""

        program = self.compile_program(source)

        with self.assertRaises(ValueError):
            SemanticAnalyzer().validate(program)

    def test_semantic_rejects_duplicate_assignment(self):

        source = """
GROSS = BASIC + HOUSE
GROSS = BASIC + MEDICAL
NET = GROSS - DEDUCTIONS
"""

        program = self.compile_program(source)

        with self.assertRaises(ValueError):
            SemanticAnalyzer().validate(program)

    def test_semantic_rejects_missing_rule(self):

        source = """
GROSS = BASIC + HOUSE
"""

        program = self.compile_program(source)

        with self.assertRaises(ValueError):
            SemanticAnalyzer().validate(program)

    def test_semantic_rejects_assignment_to_base_variable(self):

        source = """
BASIC = 1000
GROSS = BASIC + HOUSE
NET = GROSS - DEDUCTIONS
"""

        program = self.compile_program(source)

        with self.assertRaises(ValueError):
            SemanticAnalyzer().validate(program)

    # -------------------------
    # INTERPRETER TESTS
    # -------------------------

    def test_interpreter_calculates_payroll(self):

        program = self.compile_program()

        result = PayrollInterpreter().execute(
            program,
            self.variables
        )

        self.assertEqual(
            result["gross_salary"],
            Decimal("29500")
        )

        self.assertEqual(
            result["net_salary"],
            Decimal("28000")
        )

    def test_interpreter_supports_arithmetic_precedence(self):

        source = """
GROSS = BASIC + HOUSE * 2
NET = GROSS - DEDUCTIONS
"""

        program = self.compile_program(source)

        result = PayrollInterpreter().execute(
            program,
            self.variables
        )

        self.assertEqual(
            result["gross_salary"],
            Decimal("30000")
        )

    def test_interpreter_rejects_missing_input(self):

        program = self.compile_program()

        incomplete_variables = {
            "BASIC": 20000,
            "HOUSE": 5000
        }

        with self.assertRaises(ValueError):

            PayrollInterpreter().execute(
                program,
                incomplete_variables
            )

    def test_interpreter_rejects_negative_input(self):

        program = self.compile_program()

        invalid_variables = dict(self.variables)
        invalid_variables["BASIC"] = -20000

        with self.assertRaises(ValueError):

            PayrollInterpreter().execute(
                program,
                invalid_variables
            )

    def test_interpreter_rejects_division_by_zero(self):

        source = """
GROSS = BASIC / (HOUSE - HOUSE) + MEDICAL
NET = GROSS - DEDUCTIONS
"""

        program = self.compile_program(source)

        with self.assertRaises(ValueError):

            PayrollInterpreter().execute(
                program,
                self.variables
            )


if __name__ == "__main__":

    unittest.main()
