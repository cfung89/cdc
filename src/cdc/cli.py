import re, sys, cmath
from enum import Enum


class CDCError(Exception):
    pass


class StackUnderflowError(CDCError):
    def __init__(self) -> None:
        super().__init__("stack underflow")


class InvalidTokenError(CDCError):
    def __init__(self) -> None:
        super().__init__("invalid token")


class DivisionByZeroError(CDCError):
    def __init__(self) -> None:
        super().__init__("division by zero")


KEYWORDS = {"push", "pop", "add", "sub", "mul", "div", "delete"}


def normalize(s: str) -> str:
    n = ""
    for i in s:
        if i.isspace():
            continue
        if i.isalpha():
            n += i.lower()
        else:
            n += i
    n = re.sub(r"j(\d*\.?\d*)", r"\1j", n)
    return n


def interpret() -> list[complex]:
    equation = sys.argv[1:]
    stack: list[complex] = []
    result: list[complex] = []

    i = 0
    n = len(equation)

    while i < n:
        cmd = normalize(equation[i])
        i += 1

        match cmd:
            case "push":
                num = ""
                while i < n and equation[i] not in KEYWORDS:
                    num += equation[i]
                    i += 1
                try:
                    val = complex(normalize(num))
                except ValueError:
                    raise InvalidTokenError()
                stack.append(val)
            case "pop":
                if len(stack) <= 0:
                    raise StackUnderflowError()
                result.append(stack.pop())
            case "add":
                if len(stack) < 2:
                    raise StackUnderflowError()
                a = stack.pop()
                b = stack.pop()
                stack.append(a + b)
            case "sub":
                if len(stack) < 2:
                    raise StackUnderflowError()
                b = stack.pop()
                a = stack.pop()
                stack.append(a - b)
            case "mul":
                if len(stack) < 2:
                    raise StackUnderflowError()
                b = stack.pop()
                a = stack.pop()
                stack.append(a * b)
            case "div":
                if len(stack) < 2:
                    raise StackUnderflowError()
                b = stack.pop()
                a = stack.pop()
                if b == 0:
                    raise DivisionByZeroError()
                stack.append(a / b)
            case "delete":
                if len(stack) < 1:
                    raise StackUnderflowError()
                stack.pop()
            case _:
                raise InvalidTokenError()

    return result


def print_num(num: complex):
    format_num = lambda n: int(n) if n.is_integer() else n
    real = format_num(num.real)
    sign = "-" if num.imag < 0 else "+"
    imag = format_num(abs(num.imag))
    print(f"{real} {sign} j{imag}")


def main():
    try:
        result = interpret()
    except CDCError as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        exit(1)
    for num in result:
        print_num(num)
