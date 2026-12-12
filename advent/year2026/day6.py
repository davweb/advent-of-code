# -*- coding: utf-8 -*-

from collections import defaultdict
from itertools import product


def read_input(filename='input/2026/day6-input.txt'):
    data = []

    with open(filename, encoding='utf8') as file:
        for line in file.readlines():
            a, b = line.split("-")
            int_a = [int(i) for i in a.split(',')]
            int_b = [int(i) for i in b.split(',')]
            data.append((int_a, int_b))

    return data


def distances(atlas, start):
    unvisited = set(atlas.keys())
    distance = {start: 0}

    while unvisited:
        node = sorted((n for n in unvisited if n in distance), key=lambda n: distance[n])[0]
        unvisited.remove(node)
        next_distance = distance[node] + 1

        for neighbour in atlas[node]:
            if neighbour not in unvisited:
                continue
            if neighbour not in distance or next_distance < distance[neighbour]:
                distance[neighbour] = next_distance

    return distance


def part1(data):
    """
    >>> part1(read_input())
    849
    """

    connections = defaultdict(set)

    for a, b in data:
        for start, end in product(a, b):
            connections[start].add(end)
            connections[end].add(start)

    corners = []

    for start, ends in connections.items():
        if len(ends) == 2:
            corners.append(distances(connections, start))

    for node in connections:
        d = [c[node] for c in corners]
        if all(d[0] == i for i in d):
            return node

    raise ValueError()


# def part2(data):
#     """
#     >>> part2(read_input())
#     0
#     """
#
#     return 0


def main():
    print(part1(read_input()))
    # print(part2(read_input()))


if __name__ == "__main__":
    main()
