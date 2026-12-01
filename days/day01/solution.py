"""Advent of Code 2026 - Day 1."""

from aoc import read_lines

def read_and_count(data: str):
    lines = read_lines(data)
    counts = {}
    for line in lines:
        category = int(line)
        if category not in counts:
            counts[category] = 0
        counts[category] += 1
    sorted_counts = sorted(counts.items(), key=lambda item: item[1])
    return sorted_counts

def part1(data: str):
    sorted_counts = read_and_count(data)
    sorted_counts.reverse()

    result = sorted_counts[0][0]*sorted_counts[1][0]*sorted_counts[2][0]
    return result

def part2(data: str):
    sorted_counts = read_and_count(data)

    result = sorted_counts[0][0]*sorted_counts[1][0]*sorted_counts[2][0]
    return result