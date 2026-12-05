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
    joltage = 0
    for bank in inp:
        bank_max = 0
        for i, c1 in enumerate(bank):
            for c2 in bank[i+1:]:
                bank_max = max(int(c1 + c2), bank_max)
        joltage += bank_max
    return joltage


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.read(get_data(day=3, year=2024))
    print(solve(inp))
