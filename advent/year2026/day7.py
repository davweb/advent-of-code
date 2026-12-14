# -*- coding: utf-8 -*-

import re

AT_PATTERN = re.compile(r'([A-Z]+) is at (\d+),(\d+)')
BETWEEN_PATTERN = re.compile(r'([A-Z]+) is between ([A-Z]+) and ([A-Z]+)')
FROM_PATTERN = re.compile(r'([A-Z]+) is ([+-]\d+),([+-]\d+) from ([A-Z]+)')


def read_input(filename='input/2026/day7-input.txt'):
    with open(filename, encoding='utf8') as file:
        return [parse_instruction(line.strip()) for line in file]


def parse_instruction(instruction):
    """
    >>> parse_instruction("NPKT is between QWSFV and KGKHP")
    ('between', ('NPKT', 'QWSFV', 'KGKHP'))
    >>> parse_instruction("F is +263,+4 from KSW")
    ('from', ('F', 'KSW', 263, 4))
    >>> parse_instruction("NWFB is at 20297,15728")
    ('at', ('NWFB', 20297, 15728))
    """

    if match := AT_PATTERN.match(instruction):
        return ("at", (match[1], int(match[2]), int(match[3])))

    if match := BETWEEN_PATTERN.match(instruction):
        return ("between", match.groups((1, 2, 3)))

    if match := FROM_PATTERN.match(instruction):
        return ("from", (match[1], match[4], int(match[2]), int(match[3])))

    raise ValueError(f"Did not match {instruction}")


def find_location(data, end):
    queue = list(data)
    locations = {}

    while end not in locations:
        kind, detail = queue.pop(0)

        match kind:
            case "at":
                name, x, y = detail
                locations[name] = (x, y)
            case "from":
                name, start, x, y = detail

                if start in locations:
                    start_location = locations[start]
                    locations[name] = (start_location[0] + x, start_location[1] + y)
                elif name in locations:
                    name_location = locations[name]
                    locations[start] = (name_location[0] - x, name_location[1] - y)
                else:
                    queue.append((kind, detail))
            case "between":
                name, a, b = detail

                if a in locations and b in locations:
                    x = (locations[a][0] + locations[b][0]) // 2
                    y = (locations[a][1] + locations[b][1]) // 2
                    locations[name] = (x, y)
                elif name in locations and a in locations:
                    x = locations[a][0] + (locations[name][0] - locations[a][0]) * 2
                    y = locations[a][1] + (locations[name][1] - locations[a][1]) * 2
                    locations[b] = (x, y)
                elif name in locations and b in locations:
                    x = locations[b][0] - (locations[b][0] - locations[name][0]) * 2
                    y = locations[b][1] - (locations[b][1] - locations[name][1]) * 2
                    locations[a] = (x, y)
                else:
                    queue.append((kind, detail))
            case _:
                pass

    return locations[end]


def part1(data):
    """
    >>> part1(read_input('input/2026/day7-sample.txt'))
    (10185, 13797)
    >>> part1(read_input())
    (19621, 15815)
    """

    return find_location(data, 'SHOVEL')


def part2(_):
    """
    >>> part2(read_input('input/2026/day7-sample.txt'))
    0
    """

    return 0


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
