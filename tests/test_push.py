from typing import Callable

from tests.conftest import Result

CLI = Callable[[str], Result]

def test_push_real1(cli: CLI):
    res = cli("push 5 pop")

    assert res.stdout == "5 + j0"
    assert res.exit_code == 0

def test_push_cplx1(cli: CLI):
    res = cli("push -2.5-j0.25 pop")

    assert res.stdout == "-2.5 - j0.25"
    assert res.exit_code == 0

def test_push_cplx2(cli: CLI):
    res = cli("push 3 + j 4 pop")

    assert res.stdout == "3 + j4"
    assert res.exit_code == 0
