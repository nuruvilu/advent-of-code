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
    s = 0
    for line in inp:
        line_split = line.split()
        target_lights = tuple(c == '#' for c in line_split[0][1:-1])
        joltage = [int(n) for n in line_split[-1][1:-1].split(',')]
        buttons = [[int(n) for n in button[1:-1].split(',')] for button in line_split[1:-1]]
        q = [(0, tuple([False] * len(target_lights)))]
        visited = set()
        while q:
            d, curr_lights = q.pop(0)
            if curr_lights == target_lights:
                #print(d)
                s += d
                break
            if curr_lights in visited:
                continue
            visited.add(curr_lights)
            for button in buttons:
                new_lights = list(curr_lights)
                for light in button:
                    new_lights[light] = not new_lights[light]
                new_lights = tuple(new_lights)
                q.append((d + 1, new_lights))
    return s


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.readgridnums(get_data(day=10, year=2024))
    print(solve(inp))
