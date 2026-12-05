import math
import operator

import sys
sys.path.append('..')

from collections import deque, defaultdict
from heapq import heappush, heappop
from functools import reduce
from pathlib import Path

import common as aoc
from aocd import get_data


def solve(inp):
    connected = defaultdict(set)
    hist = set()
    for conn in inp:
        l, r = conn.split('-')
        connected[l].add(r)
        connected[r].add(l)
        if l.startswith('t'):
            hist.add(l)
        if r.startswith('t'):
            hist.add(r)
    counted = set()
    for host in hist:
        conns = list(connected[host])
        for i, l in enumerate(conns):
            for r in conns[i+1:]:
                if l in connected[r] and r in connected[l]:
                    counted.add(tuple(sorted((host, l, r))))
    return len(counted)


if __name__ == '__main__':
    #inp = aoc.readlines(Path('sample.txt'))
    inp = aoc.readlines(get_data(day=23, year=2024))
    print(solve(inp))
