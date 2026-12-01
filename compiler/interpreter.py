
"""
Payroll Calculation Language (PCL)

Module: interpreter.py
Purpose: Execute a semantically validated AST.
"""

from decimal import (
    Decimal,
    InvalidOperation,
    DivisionByZero,
    DecimalException
)

from compiler.tokens import TokenType

from compiler.ast_nodes import (
    Number,
    Variable,
    BinaryOperation,
    UnaryOperation
)

from compiler.semantic import SemanticAnalyzer


class PayrollInterpreter:

    def __init__(self):

        self.semantic_analyzer = SemanticAnalyzer()

    def execute(self, program, variables):

        # Step 1: Validate program semantics.
        self.semantic_analyzer.validate(program)

        # Step 2: Normalize input variable names and values.
        environment = {}

        for name, value in variables.items():

            normalized_name = name.strip().upper()

            try:
                decimal_value = Decimal(str(value))

            except (InvalidOperation, ValueError):
                raise ValueError(
                    f"Invalid numeric value for {normalized_name}."
                )

            if not decimal_value.is_finite():
                raise ValueError(
                    f"{normalized_name} must be a finite number."
                )

            if decimal_value < 0:
                raise ValueError(
                    f"{normalized_name} cannot be negative."
                )

            environment[normalized_name] = decimal_value

        # Step 3: Check required input variables.
        required_variables = (
            SemanticAnalyzer.BASE_VARIABLES
        )

        missing = required_variables - set(environment)

        if missing:

            raise ValueError(
                "Missing input variable(s): "
                + ", ".join(sorted(missing))
            )

        # Step 4: Execute assignments in order.
        try:

            for statement in program.statements:

                result = self._evaluate(
                    statement.expression,
                    environment
                )

                environment[statement.name] = result

        except (DivisionByZero, ZeroDivisionError):
            raise ValueError(
                "Division by zero is not allowed."
            )

        except DecimalException as error:
            raise ValueError(
                f"Arithmetic error: {error}"
            ) from error

        # Step 5: Return payroll results.
        return {
            "gross_salary": environment["GROSS"],
            "net_salary": environment["NET"]
        }

    def _evaluate(self, node, environment):

        if isinstance(node, Number):
            return Decimal(node.value)

        if isinstance(node, Variable):

            if node.name not in environment:
                raise ValueError(
                    f"Variable {node.name} has no value."
                )

            return environment[node.name]

        if isinstance(node, UnaryOperation):

            value = self._evaluate(
                node.operand,
                environment
            )

            if node.operator == TokenType.MINUS:
                return -value

            return value

        if isinstance(node, BinaryOperation):

            left = self._evaluate(
                node.left,
                environment
            )

            right = self._evaluate(
                node.right,
                environment
            )

            if node.operator == TokenType.PLUS:
                return left + right

            if node.operator == TokenType.MINUS:
                return left - right

            if node.operator == TokenType.MULTIPLY:
                return left * right

            if node.operator == TokenType.DIVIDE:

                if right == 0:
                    raise ValueError(
                        "Division by zero is not allowed."
                    )

                return left / right

        raise ValueError(
            "Unsupported AST node during interpretation."
        )
