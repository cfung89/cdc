from typing import Callable

from tests.conftest import Result, CLI


def test_add_real1(cli: CLI):
    res = cli("push 2 push 5 add pop")

    assert res.stdout == "7 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0
