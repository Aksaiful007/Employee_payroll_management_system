
"""
Payroll Calculation Language (PCL)

Module: lexer.py
Purpose: Convert source code into a sequence of tokens.
"""

from compiler.tokens import Token, TokenType


class Lexer:

    def __init__(self, source):

        self.source = source
        self.position = 0
        self.line = 1
        self.column = 1

    def _current_char(self):

        if self.position >= len(self.source):
            return None

        return self.source[self.position]

    def _advance(self):

        char = self._current_char()

        if char is None:
            return

        self.position += 1

        if char == "\n":
            self.line += 1
            self.column = 1
        else:
            self.column += 1

    def _make_token(self, token_type, value, line, column):

        return Token(
            token_type,
            value,
            line,
            column
        )

    def _read_number(self):

        start_line = self.line
        start_column = self.column

        number = ""
        decimal_points = 0

        while True:

            char = self._current_char()

            if char is None:
                break

            if char.isdigit():

                number += char
                self._advance()

            elif char == ".":

                decimal_points += 1

                if decimal_points > 1:
                    raise SyntaxError(
                        f"Invalid number at line {self.line}, "
                        f"column {self.column}."
                    )

                number += char
                self._advance()

            else:
                break

        if number == ".":
            raise SyntaxError(
                f"Invalid number at line {start_line}, "
                f"column {start_column}."
            )

        return self._make_token(
            TokenType.NUMBER,
            number,
            start_line,
            start_column
        )

    def _read_identifier(self):

        start_line = self.line
        start_column = self.column

        identifier = ""

        while True:

            char = self._current_char()

            if char is None:
                break

            if char.isalnum() or char == "_":

                identifier += char
                self._advance()

            else:
                break

        return self._make_token(
            TokenType.IDENTIFIER,
            identifier.upper(),
            start_line,
            start_column
        )

    def tokenize(self):

        tokens = []

        while self._current_char() is not None:

            char = self._current_char()

            if char in " \t\r":
                self._advance()
                continue

            if char == "\n":

                tokens.append(
                    self._make_token(
                        TokenType.NEWLINE,
                        "\\n",
                        self.line,
                        self.column
                    )
                )

                self._advance()
                continue

            if char == "#":

                while (
                    self._current_char() is not None
                    and self._current_char() != "\n"
                ):
                    self._advance()

                continue

            if char.isdigit():

                tokens.append(self._read_number())
                continue

            if char.isalpha() or char == "_":

                tokens.append(self._read_identifier())
                continue

            symbols = {

                "+": TokenType.PLUS,
                "-": TokenType.MINUS,
                "*": TokenType.MULTIPLY,
                "/": TokenType.DIVIDE,

                "(": TokenType.LEFT_PAREN,
                ")": TokenType.RIGHT_PAREN,

                "=": TokenType.EQUALS
            }

            if char in symbols:

                tokens.append(
                    self._make_token(
                        symbols[char],
                        char,
                        self.line,
                        self.column
                    )
                )

                self._advance()
                continue

            raise SyntaxError(
                f"Unexpected character {char!r} "
                f"at line {self.line}, "
                f"column {self.column}."
            )

        tokens.append(
            Token(
                TokenType.EOF,
                "",
                self.line,
                self.column
            )
        )

        return tokens
