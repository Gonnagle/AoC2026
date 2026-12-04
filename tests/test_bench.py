"""Tests for configuring and running example inputs."""

import json
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from aoc import cli, io


@pytest.fixture
def day(tmp_path, monkeypatch):
    monkeypatch.setattr(io, "DAYS_DIR", tmp_path)
    directory = tmp_path / "day01"
    directory.mkdir()
    (directory / "solution.py").write_text("")
    (directory / "input.txt").write_text("real\n")
    (directory / "test_input.txt").write_text("shared\n")
    (directory / "test_input_part2.txt").write_text("part2\n")
    (directory / "extra.txt").write_text("extra\n")
    monkeypatch.setattr(
        cli, "load_solution",
        lambda _: SimpleNamespace(part1=lambda data: data, part2=lambda data: data.upper()),
    )
    return directory


def test_default_inputs_and_real_input_are_unchanged(day):
    (day / "expected.json").write_text(json.dumps({"part1": "shared", "part2": "PART2"}))
    assert io.load_test_cases(1, 1) == [(None, "shared")]
    assert cli.solve(1, 1, test=True) == "shared"
    assert cli.solve(1, 2, test=True) == "PART2"
    assert cli.solve(1, 1) == "real"
    assert cli.solve(1, 2) == "REAL"
    (day / "test_input_part2.txt").unlink()
    assert cli.solve(1, 2, test=True) == "SHARED"


def test_cli_runs_each_part_case_and_reports_failures(day, capsys):
    (day / "expected.json").write_text(json.dumps({
        "part1": {"test_input.txt": "shared", "extra.txt": "wrong", "missing.txt": 1},
        "part2": {"extra.txt": "EXTRA", "test_input.txt": None},
    }))
    assert cli.main(["run", "1", "--test"]) == 1
    output = capsys.readouterr().out
    assert "Part 1 (test_input.txt): shared" in output
    assert "Part 1 (extra.txt): extra" in output
    assert "FAIL (expected wrong)" in output
    assert "Part 1 (missing.txt): Missing input file:" in output
    assert "Part 2 (extra.txt): EXTRA" in output
    assert "Part 2 (test_input.txt): SHARED" in output
    assert output.count("  OK") == 2
    assert cli.main(["run", "1", "--test", "--part", "2"]) == 0
    assert "Part 1" not in capsys.readouterr().out


def test_mixed_and_empty_example_sets(day, capsys):
    (day / "expected.json").write_text(json.dumps({
        "part1": {"extra.txt": "extra"},
        "part2": "PART2",
    }))
    assert cli.main(["run", "1", "--test"]) == 0
    output = capsys.readouterr().out
    assert "Part 1 (extra.txt): extra" in output
    assert "Part 2: PART2" in output

    (day / "expected.json").write_text(json.dumps({"part1": {}, "part2": None}))
    assert io.load_test_cases(1, 1) == []
    assert cli.main(["run", "1", "--test", "--part", "1"]) == 0
    assert "Part 1: no test cases" in capsys.readouterr().out


def test_pytest_collects_every_configured_example(day):
    (day / "expected.json").write_text(json.dumps({
        "part1": {"test_input.txt": "shared", "extra.txt": "incorrect"},
        "part2": {"extra.txt": "EXTRA", "test_input.txt": None},
    }))
    script = """
import sys
from pathlib import Path
from types import SimpleNamespace
import pytest
from aoc import cli, io
io.DAYS_DIR = Path(sys.argv[1])
cli.load_solution = lambda _: SimpleNamespace(
    part1=lambda data: data, part2=lambda data: data.upper()
)
sys.exit(pytest.main([sys.argv[2], "-v", "--tb=no"]))
"""
    result = subprocess.run(
        [sys.executable, "-c", script, str(day.parent), str(Path(__file__).with_name("test_days.py"))],
        cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True, check=False,
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert "day01-part1-test_input.txt] PASSED" in result.stdout
    assert "day01-part1-extra.txt] FAILED" in result.stdout
    assert "day01-part2-extra.txt] PASSED" in result.stdout
    assert "day01-part2-test_input.txt] SKIPPED" in result.stdout


def test_explicit_input_must_be_a_filename(day):
    with pytest.raises(ValueError, match="Invalid test input filename"):
        io.read_test_input(1, filename="../input.txt")
