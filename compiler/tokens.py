
"""
Payroll Calculation Language (PCL)

Module: tokens.py
Purpose: Define token types and token structure.
"""

from dataclasses import dataclass
from enum import Enum, auto


class TokenType(Enum):

    IDENTIFIER = auto()
    NUMBER = auto()

    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    DIVIDE = auto()

    LEFT_PAREN = auto()
    RIGHT_PAREN = auto()

    EQUALS = auto()

    NEWLINE = auto()
    EOF = auto()


@dataclass
class Token:

    token_type: TokenType
    value: str
    line: int
    column: int

    def __repr__(self):

        return (
            f"Token({self.token_type.name}, "
            f"{self.value!r}, "
            f"line={self.line}, "
            f"column={self.column})"
        )
