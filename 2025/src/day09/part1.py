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
    corners = [tuple(int(n) for n in line.split(',')) for line in inp]
    max_size = 0
    for i, (x, y) in enumerate(corners):
        for (xx, yy) in corners[i + 1:]:
            dx = abs(x - xx) + 1
            dy = abs(y - yy) + 1
            max_size = max(dy * dx, max_size)
    return max_size


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.read(get_data(day=9, year=2024))
    print(solve(inp))
