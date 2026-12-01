"""Locating and reading puzzle input files."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAYS_DIR = ROOT / "days"

INPUT_FILE = "input.txt"
TEST_INPUT_FILE = "test_input.txt"
EXPECTED_FILE = "expected.json"


def day_name(day: int) -> str:
    return f"day{day:02d}"


def day_dir(day: int) -> Path:
    return DAYS_DIR / day_name(day)


def _read(path: Path) -> str:
    if not path.is_file():
        raise FileNotFoundError(f"Missing input file: {path}")
    # Strip only the trailing newline(s) so leading whitespace is preserved.
    return path.read_text().rstrip("\n")


def read_input(day: int) -> str:
    """Return the real puzzle input for ``day`` as a string."""
    return _read(day_dir(day) / INPUT_FILE)


def read_test_input(day: int, part: int | None = None) -> str:
    """Return the example input for ``day``.

    If a part-specific file (``test_input_part2.txt``) exists it is used for
    that part, otherwise the shared ``test_input.txt`` is returned.
    """
    directory = day_dir(day)
    if part is not None:
        specific = directory / f"test_input_part{part}.txt"
        if specific.is_file():
            return _read(specific)
    return _read(directory / TEST_INPUT_FILE)


def read_lines(text: str) -> list[str]:
    """Split puzzle input into lines."""
    return text.splitlines()


def load_expected(day: int) -> dict[str, object]:
    """Return expected example answers, e.g. ``{"part1": 42, "part2": null}``."""
    path = day_dir(day) / EXPECTED_FILE
    if not path.is_file():
        return {"part1": None, "part2": None}
    return json.loads(path.read_text())
