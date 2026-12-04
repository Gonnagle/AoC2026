"""Check every day's solution against its example input and expected.json.

A case is skipped while the expected answer is ``null`` or the part still
raises ``NotImplementedError``.
"""

import pytest

from aoc.cli import solve
from aoc.io import DAYS_DIR, load_test_cases


def _days() -> list[int]:
    return sorted(
        int(path.name[3:])
        for path in DAYS_DIR.glob("day[0-9][0-9]")
        if (path / "solution.py").is_file()
    )


CASES = [
    (day, part, filename, expected)
    for day in _days()
    for part in (1, 2)
    for filename, expected in load_test_cases(day, part)
]


@pytest.mark.parametrize(
    "day,part,filename,expected",
    CASES,
    ids=[f"day{d:02d}-part{p}" + (f"-{name}" if name else "") for d, p, name, _ in CASES],
)
def test_example(day: int, part: int, filename: str | None, expected: object) -> None:
    if expected is None:
        pytest.skip("no expected answer in expected.json")
    try:
        answer = solve(day, part, test=True, test_filename=filename)
    except NotImplementedError:
        pytest.skip("not implemented")
    assert str(answer) == str(expected)
