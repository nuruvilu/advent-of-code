import math
import operator

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce, cmp_to_key, cache
from pathlib import Path
from collections import defaultdict
from multiprocessing import Pool

import common as aoc
from aocd import get_data


def solve(inp):
    q = [aoc.findingrid(inp, 'S')]
    visited = set()
    split_count = 0
    while q:
        #print(q)
        i, j = q.pop(0)
        if (i, j) in visited or not aoc.inbounds2(i, j, len(inp), len(inp[0])):
            continue
        visited.add((i, j))
        if inp[i][j] == '^':
            q.append((i, j - 1))
            q.append((i, j + 1))
            split_count += 1
        else:
            q.append((i + 1, j))
    return split_count


if __name__ == '__main__':
    inp = aoc.readgrid(Path('input.txt'))
    #inp = aoc.readlines(get_data(day=7, year=2024))
    print(solve(inp))
