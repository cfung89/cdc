from typing import Callable

from tests.conftest import Result, CLI


def test_div_real1(cli: CLI):
    res = cli("push 8 push 2 div pop")

    assert res.stdout == "4 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0
