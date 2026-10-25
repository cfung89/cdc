from typing import Callable

from tests.conftest import Result, CLI


def test_del_real1(cli: CLI):
    res = cli("push 1 push 2 delete pop")

    assert res.stdout == "1 + j0"
    assert res.stderr == ""
    assert res.exit_code == 0
