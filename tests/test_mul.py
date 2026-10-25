from typing import Callable

from tests.conftest import Result, CLI


def test_mul_real1(cli: CLI):
    res = cli("push 3 push -2 mul pop")

    assert res.stdout == "-6 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_mul_cplx1(cli: CLI):
    res = cli("push 1+j2 push 3-j4 mul pop")

    assert res.stdout == "11 + j2"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_mul_err1(cli: CLI):
    res = cli("mul")

    assert res.stderr == "Error: stack underflow"
    assert res.exit_code == 1
