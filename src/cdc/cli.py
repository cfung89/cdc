import sys, cmath
from enum import Enum

KEYWORDS = {"push", "pop"}


def interpret() -> complex | None:
    equation = sys.argv[1:]
    stack: list[complex] = []
    normalize = lambda s: s.strip().lower()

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
                return stack.pop()
            case _:
                pass

    return None


def print_complex(num: complex):
    format_num = lambda n: int(n) if n.is_integer() else n
    real = format_num(num.real)
    sign = "+" if num.imag <= 0 else "-"
    imag = format_num(abs(num.imag))
    print(f"{real} {sign} j{imag}")


def main():
    num = interpret()
    if num is None:
        print("Error")
        exit(1)
    print_complex(num)
