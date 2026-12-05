import math
import operator

import sys
from collections import defaultdict

sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce
from pathlib import Path

import common as aoc
from aocd import get_data


def solve(inp):
    nums_rows = [list(line) for line in inp[:-1]]
    nums_rotated = [[]]
    for n in (''.join(x) for x in aoc.rotate_counterclock(nums_rows)):
        if n.strip():
            nums_rotated[-1].append(int(n))
        else:
            nums_rotated.append([])
    nums_table = list(reversed(nums_rotated))
    print(nums_table)
    operators = inp[-1].split()
    s = 0
    for i, op in enumerate(operators):
        if op == '+':
            s += sum(nums_table[i])
        elif op == '*':
            s += reduce(operator.mul, nums_table[i])
    return s


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.readgrid(get_data(day=6, year=2024))
    print(solve(inp))
