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


NUM_BATTERIES = 12


def solve(inp):
    joltage = 0
    for bank in inp:
        bank_max = []
        for i, c1 in enumerate(bank):
            for j, c2 in enumerate(bank_max):
                if len(bank) - (i - j) >= NUM_BATTERIES and c1 > c2:
                    bank_max[j] = c1
                    bank_max = bank_max[:j + 1]
                    break
            else:
                if len(bank_max) < NUM_BATTERIES:
                    bank_max.append(c1)
        joltage += int(''.join(bank_max))
    return joltage


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.read(get_data(day=3, year=2024))
    print(solve(inp))
