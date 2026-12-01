
"""
Payroll Calculation Language (PCL)

Module: semantic.py
Purpose: Perform semantic validation on the AST.
"""


class SemanticAnalyzer:

    BASE_VARIABLES = {
        "BASIC",
        "HOUSE",
        "MEDICAL",
        "TRANSPORT",
        "BONUS",
        "DEDUCTIONS"
    }

    DERIVED_VARIABLES = {
        "GROSS",
        "NET"
    }

    def validate(self, program):

        defined_variables = set(self.BASE_VARIABLES)
        assigned_variables = set()

        for statement in program.statements:

            target = statement.name

            if target in self.BASE_VARIABLES:
                raise ValueError(
                    f"Cannot overwrite built-in variable: {target}"
                )

            if target not in self.DERIVED_VARIABLES:
                raise ValueError(
                    f"Unknown assignment target: {target}"
                )

            if target in assigned_variables:
                raise ValueError(
                    f"Variable {target} is assigned more than once."
                )

            self._validate_expression(
                statement.expression,
                defined_variables
            )

            defined_variables.add(target)
            assigned_variables.add(target)

        missing = self.DERIVED_VARIABLES - assigned_variables

        if missing:
            missing_names = ", ".join(sorted(missing))

            raise ValueError(
                f"Missing required payroll rule(s): {missing_names}"
            )

        return True

    def _validate_expression(self, node, defined_variables):

        from compiler.ast_nodes import (
            Number,
            Variable,
            BinaryOperation,
            UnaryOperation
        )

        if isinstance(node, Number):
            return

        if isinstance(node, Variable):

            if node.name not in defined_variables:

                raise ValueError(
                    f"Undefined variable: {node.name}"
                )

            return

        if isinstance(node, BinaryOperation):

            self._validate_expression(
                node.left,
                defined_variables
            )

            self._validate_expression(
                node.right,
                defined_variables
            )

            return

        if isinstance(node, UnaryOperation):

            self._validate_expression(
                node.operand,
                defined_variables
            )

            return

        raise ValueError(
            "Invalid expression node in semantic analysis."
        )
