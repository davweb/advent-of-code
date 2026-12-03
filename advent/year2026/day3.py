# -*- coding: utf-8 -*-

from itertools import product


def read_input():
    with open('input/2026/day3-input.txt', encoding='utf-8') as file:
        return {(x, y) for y, line in enumerate(file) for x, cell in enumerate(line.strip()) if cell == '#'}


def part1(data):
    """
    >>> part1({(0,0), (2,0), (4,0), (0,2), (2,2), (4,2), (0,4), (2,4), (4,4)})
    5
    >>> part1(read_input())
    394
    """

    max_x = max(x for x, _ in data)
    max_y = max(y for _, y in data)
    count = 0

    for left, top in product(range(0, max_x), range(0, max_y)):
        if (left, top) in data:
            max_size = min(max_x - left, max_y - top)
            for size in range(1, max_size + 1):
                if (left + size, top) in data \
                        and (left, top + size) in data \
                        and (left + size, top + size) in data:
                    count += 1

    return count


def part2(data):
    """
    >>> part2(read_input())
    1968
    """

    max_x = max(x for x, _ in data)
    max_y = max(y for _, y in data)
    count = 0

    for left, top in product(range(0, max_x), range(0, max_y)):
        if (left, top) in data:
            for d1, d2 in product(range(1, max_x - left + 1), range(0, max_y - top + 1)):
                if (left + d1, top + d2) in data \
                        and (left + d1 - d2, top + d2 + d1) in data \
                        and (left - d2, top + d1) in data:
                    count += 1

    return count


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
