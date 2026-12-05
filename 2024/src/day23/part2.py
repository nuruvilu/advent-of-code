import math
import operator

import sys
sys.path.append('..')

from collections import deque, defaultdict
from heapq import heappush, heappop
from functools import reduce, cache
from pathlib import Path
from itertools import combinations

import common as aoc
from aocd import get_data


def solve(inp):
    connected = defaultdict(set)
    for conn in inp:
        l, r = conn.split('-')
        connected[l].add(r)
        connected[r].add(l)
    
    cliques = []

    def bron_kerbosch(r, p, x):
        if not p and not x:
            cliques.append(r)
            return
        pivot = list(p | x)[0]
        for v in p - connected[pivot]:
            bron_kerbosch(r | {v}, p & connected[v], x & connected[v])
            p -= {v}
            x |= {v}

    bron_kerbosch(set(), set(connected.keys()), set())
    return ','.join(sorted(sorted(cliques, key = lambda c: len(c))[-1]))


if __name__ == '__main__':
    #inp = aoc.readlines(Path('sample.txt'))
    inp = aoc.readlines(get_data(day=23, year=2024))
    print(solve(inp))
