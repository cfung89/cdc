from typing import Callable

from tests.conftest import Result, CLI


def test_pop_err1(cli: CLI):
    res = cli("pop")

    assert res.stderr == "Error: stack underflow"
    assert res.exit_code == 1
