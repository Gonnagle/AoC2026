"""Advent of Code 2026 - Day 2."""

from aoc import read_lines
from collections import Counter

def part1(data: str):
    waypoints = 'roygbv'
    current_point_idx = 0
    steps = 0

    lines = read_lines(data)
    path = lines[0]
    program_idx = 0
    while program_idx < len(path):
        next_point = path[program_idx]
        if(next_point == waypoints[current_point_idx]):
            steps += len(waypoints)
        else:
            while next_point != waypoints[current_point_idx]:
                current_point_idx += 1
                if(current_point_idx >= len(waypoints)):
                    current_point_idx = 0
                steps += 1
        program_idx += 1
    return steps


def part2(data: str):
    lines = read_lines(data)
    program = lines[0]
    counts = Counter(program)
    sum = counts['r']*6
    dist = 1
    dist, sum = move(counts['v'],dist,sum)
    dist, sum = move(counts['b'],dist,sum)
    dist, sum = move(counts['g'],dist,sum)
    dist, sum = move(counts['y'],dist,sum)
    dist, sum = move(counts['o'],dist,sum)

    return sum

def move(counts: int, dist: int, sum: int):
    if(counts == 0):
        return dist + 1, sum
    sum += (6-dist)+(counts-1)*6
    dist = 1
    return dist, sum