from typing import Callable

from tests.conftest import Result, CLI


def test_kw_err1(cli: CLI):
    res = cli("push foo pop")

    assert res.stderr == "Error: invalid token"
    assert res.exit_code == 1

def test_kw_err2(cli: CLI):
    res = cli("foo 3+2j pop")

    assert res.stderr == "Error: invalid token"
    assert res.exit_code == 1
