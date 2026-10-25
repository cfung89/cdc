from typing import Callable

from tests.conftest import Result, CLI


def test_mul_real1(cli: CLI):
    res = cli("push 3 push -2 mul pop")

    assert res.stdout == "-6 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0
