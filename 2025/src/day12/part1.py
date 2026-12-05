import math
import operator
import re

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce
from pathlib import Path

import common as aoc
from aocd import get_data


def solve(inp):
    trees = inp[-1]
    best_fits = [
        (0, 3, 4),
        (2, 4, 4),
        (2, 4, 4),
        (2, 5, 4),
        (2, 4, 4),
        (4, 6, 3)
    ]
    good = 0
    for tree in trees:
        r = re.match(r'(?P<size>\d+x\d+):(?P<counts>( \d+)+)', tree)
        width, height = [int(n) for n in r.group('size').split('x')]
        counts = [int(n) for n in r.group('counts').split()]
        space = width * height
        for i, count in enumerate(counts):
            c = count // 2
            s, x, y = best_fits[i]
            space -= x * y * c - s * c
        print(space)
        if space >= 0:
            good += 1
    return good


if __name__ == '__main__':
    inp = aoc.readstanzas(Path('input.txt'))
    #inp = aoc.readgrid(get_data(day=12, year=2024))
    print(solve(inp))
