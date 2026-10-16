from typing import Callable

from tests.conftest import Result, CLI


def test_add_real1(cli: CLI):
    res = cli("push 5 push 2 sub pop")

    assert res.stdout == "3 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0
