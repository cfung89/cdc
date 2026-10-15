import shlex, subprocess
from typing import Callable

import pytest


class Result:
    def __init__(self, res: subprocess.CompletedProcess) -> None:
        self.input = " ".join(res.args)
        self.stdout = res.stdout.strip()
        self.stderr = res.stderr.strip()
        self.exit_code = res.returncode

    def __repr__(self) -> str:
        return f"\nResult of `{self.input}`:\n    - stdout: '{self.stdout}'\n    - stderr: '{self.stderr}'\n    - Exit code: {self.exit_code}"


CLI = Callable[[str], Result]


@pytest.fixture
def cli() -> Callable[[str], Result]:
    def _call(inp: str) -> Result:
        return Result(
            subprocess.run(["cdc"] + shlex.split(inp), capture_output=True, text=True)
        )

    return _call
