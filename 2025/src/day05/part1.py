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
    for ingredient in inp[1]:
        for mn, mx in ranges:
            if mn <= int(ingredient) <= mx:
                fresh += 1
                break
    return fresh


if __name__ == '__main__':
    inp = aoc.readstanzas(Path('input.txt'))
    #inp = aoc.readstanzas(get_data(day=5, year=2024))
    print(solve(inp))
