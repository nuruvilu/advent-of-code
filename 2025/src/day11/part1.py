import math
import operator

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce, cache
from pathlib import Path

import common as aoc
from aocd import get_data


def solve(inp):
    output_table = {}
    for line in inp:
        line_split = line.split()
        output_table[line_split[0][:-1]] = line_split[1:]

    @cache
    def leads_to_out(label):
        if label == 'out':
            return 1
        return sum(leads_to_out(output) for output in output_table[label])

    return leads_to_out('you')


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.read(get_data(day=11, year=2024))
    print(solve(inp))
