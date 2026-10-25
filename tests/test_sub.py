from typing import Callable

from tests.conftest import Result, CLI


def test_sub_real1(cli: CLI):
    res = cli("push 5 push 2 sub pop")

    assert res.stdout == "3 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_sub_cplx1(cli: CLI):
    res = cli("push 3+j4 push 1-j2 sub pop")

    assert res.stdout == "2 + j6"
    assert res.stderr == ""
    assert res.exit_code == 0


def test_sub_err1(cli: CLI):
    res = cli("sub")

    assert res.stderr == "Error: stack underflow"
    assert res.exit_code == 1
