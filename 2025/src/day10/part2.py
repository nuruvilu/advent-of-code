import math
import operator
import re

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce
from pathlib import Path

import pulp
import common as aoc
from aocd import get_data


def solve(inp):
    s = 0
    for i, line in enumerate(inp):
        print(i, '/', len(inp))
        line_split = line.split()
        lights = tuple(c == '#' for c in line_split[0][1:-1])
        target_joltages = tuple(int(n) for n in line_split[-1][1:-1].split(','))
        buttons = [[int(n) for n in button[1:-1].split(',')] for button in line_split[1:-1]]

        prob = pulp.LpProblem("joltage", pulp.LpMinimize)
        x = [pulp.LpVariable(f'x{j}', lowBound=0, cat='Integer') for j, _ in enumerate(buttons)]
        prob += pulp.lpSum(x)
        for j, target in enumerate(target_joltages):
            prob += pulp.lpSum(x[k] for k, _ in enumerate(buttons) if j in buttons[k]) == target
        prob.solve(pulp.PULP_CBC_CMD(msg=False))
        s += int(pulp.value(prob.objective))
    return s


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.readgridnums(get_data(day=10, year=2024))
    print(solve(inp))
