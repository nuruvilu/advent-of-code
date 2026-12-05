import math
import operator

import sys
sys.path.append('..')

from heapq import heappush, heappop
from functools import reduce, cache
from pathlib import Path

import common as aoc
from aocd import get_data
from shapely.geometry import Polygon


def solve(inp):
    corners = [tuple(int(n) for n in line.split(',')) for line in inp]
    poly = Polygon(corners)
    rectangles = []
    for i, (x, y) in enumerate(corners):
        for xx, yy in corners[i + 1:]:
            x_min = min(x, xx)
            x_max = max(x, xx)
            y_min = min(y, yy)
            y_max = max(y, yy)
            rectangles.append(((x_min, y_min), (x_min, y_max), (x_max, y_max), (x_max, y_min)))
    max_size = 0
    for rectangle in rectangles:
        rect = Polygon(rectangle)
        if poly.covers(rect):
            (x_min, y_min), _, (x_max, y_max), _ = rectangle
            max_size = max(max_size, (x_max - x_min + 1) * (y_max - y_min + 1))
    return max_size


if __name__ == '__main__':
    inp = aoc.readlines(Path('input.txt'))
    #inp = aoc.read(get_data(day=9, year=2024))
    print(solve(inp))
