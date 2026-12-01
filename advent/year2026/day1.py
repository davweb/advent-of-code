# -*- coding: utf-8 -*-

from collections import Counter
from math import prod


def read_input(filename='input/2026/day1-input.txt'):
    with open(filename, encoding='utf8') as file:
        return [int(line) for line in file.readlines()]


def part1(data):
    """
    >>> part1(read_input())
    108962172
    """
    c = Counter(data)
    return prod(value for value, _ in c.most_common(3))


def part2(data):
    """
    >>> part2(read_input())
    7919340
    """
    c = Counter(data)
    least_common = sorted(c.items(), key=lambda x: x[1])
    return prod(value for value, _ in least_common[:3])


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
