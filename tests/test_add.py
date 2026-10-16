from typing import Callable

from tests.conftest import Result, CLI


def test_add_real1(cli: CLI):
    res = cli("push 2 push 5 add pop")

    assert res.stdout == "7 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_add_cplx1(cli: CLI):
    res = cli("push 3+j4 push 1-j2 add pop")

    assert res.stdout == "4 + j2"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_add_err1(cli: CLI):
    res = cli("push 3 add")

    assert res.stderr == "Error: stack underflow"
    assert res.exit_code == 1
