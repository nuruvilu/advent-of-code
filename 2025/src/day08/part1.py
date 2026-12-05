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


#LIMIT = 10
LIMIT = 1000


def solve(inp):
    boxes = [tuple(int(n) for n in line.split(',')) for line in inp]
    distances = []
    for i, b1 in enumerate(boxes):
        for b2 in boxes[i + 1:]:
            distances.append((aoc.dist(b1, b2), b1, b2))
    distances.sort(key=lambda t: t[0])
    circuits = []
    circuit_table = {}
    for _ in range(LIMIT):
        d, b1, b2 = distances.pop(0)
        #print(b1, b2)
        if b1 not in circuit_table and b2 not in circuit_table:
            circuits.append({b1, b2})
            circuit_table[b2] = circuit_table[b1] = len(circuits) - 1
        elif b1 in circuit_table and b2 in circuit_table and circuit_table[b1] != circuit_table[b2]:
            b1_loc, b2_loc = circuit_table[b1], circuit_table[b2]
            circuits[b1_loc] |= circuits[b2_loc]
            for box in circuits[b2_loc]:
                circuit_table[box] = b1_loc
            circuits[b2_loc] = set()
        elif b1 in circuit_table:
            circuits[circuit_table[b1]] |= {b2}
            circuit_table[b2] = circuit_table[b1]
        elif b2 in circuit_table:
            circuits[circuit_table[b2]] |= {b1}
            circuit_table[b1] = circuit_table[b2]
        #print(list(map(len, circuits)))
    top = list(sorted(map(len, circuits), reverse=True))
    #print(top)
    return reduce(operator.mul, (top[i] for i in range(3)))


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.readgrid(get_data(day=8, year=2024))
    print(solve(inp))
