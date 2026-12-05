import math
import operator

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce
from pathlib import Path
from collections import defaultdict

import common as aoc
from aocd import get_data


def solve(inp):
    ranges = []
    fresh = 0
    for r in inp[0]:
        mn, mx = r.split('-')
        ranges.append((int(mn), int(mx)))
    ranges = sorted(ranges, key=lambda r: (r[0], r[1]))
    print(ranges)
    i = 0
    c = 0
    while i < len(ranges) - 1:
        print(i, ranges)
        for j, (mn, mx) in enumerate(ranges[i + 1:], start=i + 1):
            if mn <= ranges[i][1]:
                ranges[i] = (ranges[i][0], max(mx, ranges[i][1]))
                ranges.pop(j)
                break
        else:
            i += 1
            if i == len(ranges) - 1 and c == 0:
                c += 1
                i = 0
    print(ranges)
    return sum(mx - mn + 1 for mn, mx in ranges)


if __name__ == '__main__':
    inp = aoc.readstanzas(Path('input.txt'))
    #inp = aoc.readstanzas(get_data(day=5, year=2024))
    print(solve(inp))
