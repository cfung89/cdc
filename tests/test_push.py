from typing import Callable

from tests.conftest import Result


def test_push_real1(cli: Callable[[str], Result]):
    res = cli("push 5 pop")

    assert res.exit_code == 0
    assert res.stdout == "5 + j0"
