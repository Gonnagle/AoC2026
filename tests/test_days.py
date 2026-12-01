"""Check every day's solution against its example input and expected.json.

A case is skipped while the expected answer is ``null`` or the part still
raises ``NotImplementedError``.
"""

import pytest

from aoc.cli import solve
from aoc.io import DAYS_DIR, load_expected


def _days() -> list[int]:
    return sorted(
        int(path.name[3:])
        for path in DAYS_DIR.glob("day[0-9][0-9]")
        if (path / "solution.py").is_file()
    )


CASES = [(day, part) for day in _days() for part in (1, 2)]


@pytest.mark.parametrize("day,part", CASES, ids=[f"day{d:02d}-part{p}" for d, p in CASES])
def test_example(day: int, part: int) -> None:
    expected = load_expected(day).get(f"part{part}")
    if expected is None:
        pytest.skip("no expected answer in expected.json")
    try:
        answer = solve(day, part, test=True)
    except NotImplementedError:
        pytest.skip("not implemented")
    assert str(answer) == str(expected)
