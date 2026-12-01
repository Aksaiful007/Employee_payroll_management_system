
"""
Payroll Calculation Language (PCL)

Module: parser.py
Purpose: Parse tokens and construct an Abstract Syntax Tree.
"""

from compiler.tokens import TokenType

from compiler.ast_nodes import (
    Program,
    Assignment,
    BinaryOperation,
    UnaryOperation,
    Number,
    Variable
)


class Parser:

    def __init__(self, tokens):

        self.tokens = tokens
        self.position = 0

    def _current_token(self):

        return self.tokens[self.position]

    def _advance(self):

        token = self._current_token()

        if token.token_type != TokenType.EOF:
            self.position += 1

        return token

    def _expect(self, token_type):

        token = self._current_token()

        if token.token_type != token_type:

            raise SyntaxError(
                f"Expected {token_type.name}, "
                f"but found {token.token_type.name} "
                f"at line {token.line}, "
                f"column {token.column}."
            )

        return self._advance()

    def parse(self):

        statements = []

        while self._current_token().token_type != TokenType.EOF:

            if self._current_token().token_type == TokenType.NEWLINE:
                self._advance()
                continue

            statements.append(self._parse_statement())

            if self._current_token().token_type == TokenType.NEWLINE:
                self._advance()

            elif self._current_token().token_type != TokenType.EOF:

                token = self._current_token()

                raise SyntaxError(
                    f"Expected a new line at "
                    f"line {token.line}, "
                    f"column {token.column}."
                )

        if not statements:
            raise SyntaxError("The program contains no statements.")

        return Program(statements)

    def _parse_statement(self):

        name = self._expect(TokenType.IDENTIFIER).value

        self._expect(TokenType.EQUALS)

        expression = self._parse_expression()

        return Assignment(name, expression)

    def _parse_expression(self):

        node = self._parse_term()

        while self._current_token().token_type in (
            TokenType.PLUS,
            TokenType.MINUS
        ):

            operator = self._advance().token_type

            right = self._parse_term()

            node = BinaryOperation(
                node,
                operator,
                right
            )

        return node

    def _parse_term(self):

        node = self._parse_factor()

        while self._current_token().token_type in (
            TokenType.MULTIPLY,
            TokenType.DIVIDE
        ):

            operator = self._advance().token_type

            right = self._parse_factor()

            node = BinaryOperation(
                node,
                operator,
                right
            )

        return node

    def _parse_factor(self):

        token = self._current_token()

        if token.token_type == TokenType.NUMBER:

            self._advance()
            return Number(token.value)

        if token.token_type == TokenType.IDENTIFIER:

            self._advance()
            return Variable(token.value)

        if token.token_type in (
            TokenType.PLUS,
            TokenType.MINUS
        ):

            operator = self._advance().token_type

            operand = self._parse_factor()

            return UnaryOperation(
                operator,
                operand
            )

        if token.token_type == TokenType.LEFT_PAREN:

            self._advance()

            node = self._parse_expression()

            self._expect(TokenType.RIGHT_PAREN)

            return node

        raise SyntaxError(
            f"Unexpected token {token.value!r} "
            f"at line {token.line}, "
            f"column {token.column}."
        )
