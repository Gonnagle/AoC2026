# AoC2026
Advent of Code 2026 solutions with Python

## Layout

```
aoc/                 # shared helpers + runner (python -m aoc)
days/dayNN/
    solution.py      # implement part1(data) and part2(data)
    input.txt        # your puzzle input (git-ignored)
    test_input.txt   # example input from the puzzle text
    test_input_part2.txt  # optional, if part 2 uses a different example
    expected.json    # expected answers and optional named example inputs
tests/test_days.py   # checks every day's examples against expected.json
```

`part1`/`part2` receive the input file contents as a string (trailing
newline stripped). `aoc.read_lines(data)` splits it into lines.

## Usage

```sh
pip install -e ".[dev]"     # or just: pip install pytest

python -m aoc new 2         # scaffold days/day02 from the template
python -m aoc run 2 --test  # run on test input and compare with expected.json
python -m aoc run 2         # run both parts on input.txt
python -m aoc run 2 -p 1    # run only part 1
pytest                      # check all days against their examples
```

Expected answers set to `null`, and parts that still raise
`NotImplementedError`, are skipped by the tests.

By default, `expected.json` contains one answer per part:

```json
{"part1": 42, "part2": 99}
```

Both parts use `test_input.txt`, unless a `test_input_part1.txt` or
`test_input_part2.txt` exists for that part. To use multiple examples or
different sets of examples for each part, replace either answer with a mapping
from input filenames in the day directory to expected answers:

```json
{
  "part1": {"test_input.txt": 42, "test_input_extra.txt": 17},
  "part2": {"test_input_part2.txt": 99, "test_input_extra.txt": 23}
}
```

Each listed example is run separately by `pytest` and `python -m aoc run N --test`.
Either part can retain a single answer while the other uses a mapping.
An empty mapping runs no examples for that part. `null` answers are skipped by
pytest; the CLI still runs those examples without checking their answers. The
real input remains the single `input.txt` shared by both parts.
