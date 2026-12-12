# -*- coding: utf-8 -*-

import re

ADD_PATTERN = re.compile(r'acc = acc \+ (-?\d+)')
SUB_PATTERN = re.compile(r'acc = (-?\d+) - acc')
ADD_LESS_PATTERN = re.compile(r'acc = acc \+ (-?\d+) if acc < (-?\d+)')
ADD_MORE_PATTERN = re.compile(r'acc = acc \+ (-?\d+) if acc > (-?\d+)')
SUB_LESS_PATTERN = re.compile(r'acc = (-?\d+) - acc if acc < (-?\d+)')
SUB_MORE_PATTERN = re.compile(r'acc = (-?\d+) - acc if acc > (-?\d+)')


def read_input(filename='input/2026/day11-input.txt'):
    with open(filename, encoding='utf8') as file:
        return [line.strip() for line in file.readlines()]


def part2(data):
    """
    >>> part2(read_input('input/2026/day11-sample.txt'))
    40
    """

    values = set([2026])

    for line in data[::-1]:
        if match := ADD_PATTERN.fullmatch(line):
            d = int(match[1])
            values = set(v - d for v in values)
        elif match := SUB_PATTERN.fullmatch(line):
            d = int(match[1])
            values = set(d - v for v in values)
        elif match := ADD_LESS_PATTERN.fullmatch(line):
            d = int(match[1])
            m = int(match[2])
            first = set(v for v in values if v >= m)
            second = set(v - d for v in values if v - d < m)
            values = first.union(second)
        elif match := ADD_MORE_PATTERN.fullmatch(line):
            d = int(match[1])
            m = int(match[2])
            first = set(v for v in values if v <= m)
            second = set(v - d for v in values if v - d > m)
            values = first.union(second)
        elif match := SUB_LESS_PATTERN.fullmatch(line):
            d = int(match[1])
            m = int(match[2])
            first = set(v for v in values if v >= m)
            second = set(d - v for v in values if d - v < m)
            values = first.union(second)
        elif match := SUB_MORE_PATTERN.fullmatch(line):
            d = int(match[1])
            m = int(match[2])
            first = set(v for v in values if v <= m)
            second = set(d - v for v in values if d - v > m)
            values = first.union(second)
        else:
            raise ValueError(line)

    return len(set(values))


def main():
    print(part2(read_input()))


if __name__ == "__main__":
    main()
