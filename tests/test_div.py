from typing import Callable

from tests.conftest import Result, CLI


def test_div_real1(cli: CLI):
    res = cli("push 8 push 2 div pop")

    assert res.stdout == "4 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_div_cplx1(cli: CLI):
    res = cli("push 4+j2 push 1+j1 div pop")

    assert res.stdout == "3 - j1"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_div_err1(cli: CLI):
    res = cli("push 1 push 0 div")

    assert res.stderr == "Error: division by zero"
    assert res.exit_code == 1


def test_div_err2(cli: CLI):
    res = cli("push 1+j0 push 0+j0 div")

    assert res.stderr == "Error: division by zero"
    assert res.exit_code == 1

def test_div_err3(cli: CLI):
    res = cli("div")

    assert res.stderr == "Error: stack underflow"
    assert res.exit_code == 1
