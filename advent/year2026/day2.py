# -*- coding: utf-8 -*-

from itertools import pairwise

WAYPOINTS = 'roygbv' * 2


def read_input(filename='input/2026/day2-input.txt'):
    with open(filename, encoding='utf8') as file:
        return list(file.read())


def distance(current, waypoint):
    """
    >>> distance('r', 'r')
    6
    >>> distance('r', 'o')
    1
    """

    current_index = WAYPOINTS.index(current)
    next_index = WAYPOINTS.index(waypoint, current_index + 1)
    return next_index - current_index


def part1(data):
    """
    >>> part1(read_input())
    3937
    """

    return sum(distance(a, b) for a, b in pairwise(['r', *data]))


def part2(data):
    """
    >>> part2(read_input())
    6397
    """

    waypoints = list(data)
    total_distance = 0
    current = 'r'

    while waypoints:
        waypoint = max(waypoints, key=lambda w: distance(current, w))
        waypoints.remove(waypoint)
        total_distance += distance(current, waypoint)
        current = waypoint

    return total_distance


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
