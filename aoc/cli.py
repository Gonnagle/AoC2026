"""Command line interface: ``python -m aoc <command>``."""

from __future__ import annotations

import argparse
import importlib
import json
import time
from types import ModuleType

from aoc.io import (
    EXPECTED_FILE,
    INPUT_FILE,
    TEST_INPUT_FILE,
    day_dir,
    day_name,
    load_test_cases,
    read_input,
    read_test_input,
)

SOLUTION_TEMPLATE = '''"""Advent of Code 2026 - Day {day}."""

from aoc import read_lines


def part1(data: str):
    lines = read_lines(data)
    raise NotImplementedError


def part2(data: str):
    lines = read_lines(data)
    raise NotImplementedError
'''


def load_solution(day: int) -> ModuleType:
    return importlib.import_module(f"days.{day_name(day)}.solution")


def solve(day: int, part: int, test: bool = False, test_filename: str | None = None):
    """Run ``part`` of ``day`` on the real (or test) input and return the answer."""
    module = load_solution(day)
    data = read_test_input(day, part, test_filename) if test else read_input(day)
    return getattr(module, f"part{part}")(data)


def cmd_run(args: argparse.Namespace) -> int:
    parts = [args.part] if args.part else [1, 2]
    label = "test input" if args.test else "input"
    print(f"Day {args.day:02d} ({label})")
    status = 0
    for part in parts:
        cases = load_test_cases(args.day, part) if args.test else [(None, None)]
        if not cases:
            print(f"  Part {part}: no test cases")
        for filename, want in cases:
            case_label = f" ({filename})" if filename is not None else ""
            start = time.perf_counter()
            try:
                answer = solve(args.day, part, test=args.test, test_filename=filename)
            except NotImplementedError:
                print(f"  Part {part}{case_label}: not implemented")
                continue
            except FileNotFoundError as exc:
                print(f"  Part {part}{case_label}: {exc}")
                status = 1
                continue
            elapsed = (time.perf_counter() - start) * 1000
            line = f"  Part {part}{case_label}: {answer}  ({elapsed:.1f} ms)"
            if args.test and want is not None:
                ok = str(answer) == str(want)
                line += "  OK" if ok else f"  FAIL (expected {want})"
                status |= 0 if ok else 1
            print(line)
    return status


def cmd_new(args: argparse.Namespace) -> int:
    directory = day_dir(args.day)
    directory.mkdir(parents=True, exist_ok=True)
    files = {
        "__init__.py": "",
        "solution.py": SOLUTION_TEMPLATE.format(day=args.day),
        INPUT_FILE: "",
        TEST_INPUT_FILE: "",
        EXPECTED_FILE: json.dumps({"part1": None, "part2": None}, indent=2) + "\n",
    }
    for name, content in files.items():
        path = directory / name
        if path.exists():
            print(f"exists  {path}")
        else:
            path.write_text(content)
            print(f"created {path}")
    return 0


def _day(value: str) -> int:
    day = int(value)
    if not 1 <= day <= 25:
        raise argparse.ArgumentTypeError("day must be between 1 and 25")
    return day


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="aoc", description="Advent of Code 2026 runner")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="run a day's solution")
    run.add_argument("day", type=_day)
    run.add_argument("-p", "--part", type=int, choices=[1, 2], help="run only this part")
    run.add_argument("-t", "--test", action="store_true", help="use test input and check expected.json")
    run.set_defaults(func=cmd_run)

    new = sub.add_parser("new", help="scaffold a new day from the template")
    new.add_argument("day", type=_day)
    new.set_defaults(func=cmd_new)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)
