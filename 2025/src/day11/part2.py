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
    def leads_to_out(label, saw_dac, saw_fft):
        if label == 'out':
            return int(saw_dac and saw_fft)
        elif label == 'dac':
            saw_dac = True
        elif label == 'fft':
            saw_fft = True
        return sum(leads_to_out(output, saw_dac, saw_fft) for output in output_table[label])

    return leads_to_out('svr', False, False)


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.read(get_data(day=11, year=2024))
    print(solve(inp))
