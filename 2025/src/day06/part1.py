import math
import operator

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce
from pathlib import Path

import common as aoc
from aocd import get_data


def solve(inp):
    nums_rows = []
    for row in inp[:-1]:
        nums_rows.append([int(n) for n in row.split()])
    operators = inp[-1].split()
    nums_rotated = aoc.rotate_clock(nums_rows)
    s = 0
    for i, op in enumerate(operators):
        if op == '+':
            s += sum(nums_rotated[i])
        elif op == '*':
            s += reduce(operator.mul, nums_rotated[i])
    return s


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.readgrid(get_data(day=6, year=2024))
    print(solve(inp))
