import sys, cmath
from enum import Enum

KEYWORDS = {"push", "pop"}


def interpret() -> list[float]:
    equation = sys.argv[1:]
    stack: list[float] = []
    result: list[float] = []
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
                stack.append(float(num))
            case "pop":
                result.append(stack.pop())
            case _:
                pass

    return result


def print_num(num: float):
    format_num = lambda n: int(n) if n.is_integer() else n
    print(f"{format_num(num)} + j0")


def main():
    result = interpret()
    for num in result:
        print_num(num)
