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
    expected.json    # {"part1": ..., "part2": ...} answers for the example
tests/test_days.py   # checks every day's example against expected.json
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
