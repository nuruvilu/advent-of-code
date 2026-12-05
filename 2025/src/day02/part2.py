import math
import operator

import sys
from collections import defaultdict

sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce
from pathlib import Path

import re
import common as aoc
from aocd import get_data, submit


def solve(inp):
    invalid_sum = 0
    for line in inp.split(','):
        first, last = line.split('-')
        first, last = int(first), int(last)
        for n in range(first, last + 1):
            s = str(n)
            table = defaultdict(set)
            for i, _ in enumerate(s, start=1):
                for j in range(1, min(i, len(s) // 2) + 1):
                    if len(s) % j == 0 and i % j == 0:
                        table[j].add(s[i-j:i])
            if [x for x in map(len, table.values()) if x == 1]:
                #print(n)
                invalid_sum += n
    return invalid_sum


if __name__ == '__main__':
    inp = aoc.read(Path('input.txt'))
    #inp = aoc.readrownums(get_data(day=2, year=2025))
    answer = solve(inp)
    print(answer)
    #submit(answer)
