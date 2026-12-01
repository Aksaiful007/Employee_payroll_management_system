
"""
Payroll Calculation Language (PCL)

Module: ast_nodes.py
Purpose: Define Abstract Syntax Tree node structures.
"""


class Program:

    def __init__(self, statements):

        self.statements = statements


class Assignment:

    def __init__(self, name, expression):

        self.name = name
        self.expression = expression


class BinaryOperation:

    def __init__(self, left, operator, right):

        self.left = left
        self.operator = operator
        self.right = right


class UnaryOperation:

    def __init__(self, operator, operand):

        self.operator = operator
        self.operand = operand


class Number:

    def __init__(self, value):

        self.value = value


class Variable:

    def __init__(self, name):

        self.name = name
