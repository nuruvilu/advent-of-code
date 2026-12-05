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
    dial = 50
    c = 0
    for line in inp:
        if line.startswith('L'):
            dial -= int(line[1:])
        else:
            dial += int(line[1:])
        dial %= 100
        if dial == 0:
            c += 1
    return c


if __name__ == '__main__':
    inp = aoc.readlines(Path('sample.txt'))
    #inp = aoc.readlines(get_data(day=1, year=2025))
    print(solve(inp))
