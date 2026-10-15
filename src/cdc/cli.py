import re, sys, cmath
from enum import Enum

KEYWORDS = {"push", "pop"}

def normalize(s: str):
    n = re.sub(r"[jJ](\d*\.?\d*)", r"\1j", s)
    return n.strip().lower()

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
                while i < n and normalize(equation[i]) not in KEYWORDS:
                    num += normalize(equation[i])
                    i += 1
                stack.append(complex(num))
            case "pop":
                result.append(stack.pop())
            case _:
                pass

    return result


def print_num(num: complex):
    format_num = lambda n: int(n) if n.is_integer() else n
    real = format_num(num.real)
    sign = "-" if num.imag < 0 else "+"
    imag = format_num(abs(num.imag))
    print(f"{real} {sign} j{imag}")


def main():
    result = interpret()
    for num in result:
        print_num(num)
