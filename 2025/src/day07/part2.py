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
    sources = defaultdict(list)
    while q:
        #print(q)
        i, j = heappop(q)
        if (i, j) in visited or not aoc.inbounds2(i, j, len(inp), len(inp[0])):
            continue
        visited.add((i, j))
        if inp[i][j] == '^':
            heappush(q, (i, j - 1))
            heappush(q, (i, j + 1))
            sources[(i, j - 1)].append((i, j))
            sources[(i, j + 1)].append((i, j))
        else:
            heappush(q, (i + 1, j))
            sources[(i + 1, j)].append((i, j))


    @cache
    def count_timelines(i, j):
        if i == 0:
            return 1
        return sum(count_timelines(ii, jj) for ii, jj in sources[(i, j)])


    return sum(count_timelines(len(inp) - 1, n) for n in range(len(inp[0])))


if __name__ == '__main__':
    inp = aoc.readgrid(Path('input.txt'))
    #inp = aoc.readlines(get_data(day=7, year=2024))
    print(solve(inp))
