
"""
Accounts Department Employee Payroll Management System

Module: rule_engine.py
Purpose: Connect the PCL compiler with the payroll system.
"""

from decimal import Decimal
from pathlib import Path

from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.interpreter import PayrollInterpreter


class PayrollRuleEngine:

    def __init__(self, rules_path=None):

        if rules_path is None:

            project_root = Path(__file__).resolve().parent.parent

            rules_path = (
                project_root
                / "rules"
                / "payroll_rules.pcl"
            )

        self.rules_path = Path(rules_path)

        self.program = None

        self.interpreter = PayrollInterpreter()

        self.reload_rules()

    def reload_rules(self):

        if not self.rules_path.exists():

            raise FileNotFoundError(
                f"Payroll rules file not found: {self.rules_path}"
            )

        source = self.rules_path.read_text(
            encoding="utf-8"
        )

        # Stage 1: Lexical analysis.
        tokens = Lexer(source).tokenize()

        # Stage 2: Syntax analysis.
        program = Parser(tokens).parse()

        # Stage 3: Semantic analysis.
        # The interpreter also performs semantic validation
        # before execution.

        from compiler.semantic import SemanticAnalyzer

        SemanticAnalyzer().validate(program)

        self.program = program

        return True

    def calculate(self, employee):

        if self.program is None:

            raise RuntimeError(
                "Payroll rules have not been compiled."
            )

        variables = {

            "BASIC": employee.basic_salary,

            "HOUSE": employee.house_allowance,

            "MEDICAL": employee.medical_allowance,

            "TRANSPORT": employee.transport_allowance,

            "BONUS": employee.bonus,

            "DEDUCTIONS": employee.deductions
        }

        results = self.interpreter.execute(
            self.program,
            variables
        )

        gross = results["gross_salary"]
        net = results["net_salary"]

        # Financial safety checks.
        if not gross.is_finite() or not net.is_finite():

            raise ValueError(
                "Payroll calculation produced a non-finite result."
            )

        if gross < 0:

            raise ValueError(
                "Calculated gross salary cannot be negative."
            )

        if net < 0:

            raise ValueError(
                "Deductions cannot exceed calculated gross salary."
            )

        return {

            "gross_salary": gross,

            "deductions": employee.deductions,

            "net_salary": net
        }
