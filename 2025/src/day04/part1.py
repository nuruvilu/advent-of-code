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
    s = 0
    for i, row in enumerate(inp):
        for j, c in enumerate(row):
            if c != '@':
                continue
            p = 0
            for (ii, jj) in aoc.adjsdiags2((i, j)):
                if aoc.inbounds2(ii, jj, len(inp), len(row)) and inp[ii][jj] == '@':
                    p += 1
                if p >= 4:
                    break
            else:
                s += 1
    return s


if __name__ == '__main__':
    inp = aoc.readgrid(Path('input.txt'))
    #inp = aoc.readgrid(get_data(day=4, year=2024))
    print(solve(inp))
