# -*- coding: utf-8 -*-

from itertools import cycle


def read_input(filename='input/2026/day4-input.txt'):
    with open(filename, encoding='utf8') as file:
        return [line.strip() for line in file]


def produces(short, long):
    """
    >>> produces("ovyvo", "o??v???y")
    True
    >>> produces("rvyvo", "o??v???y")
    False
    """

    return all(l in (s, "?") for s, l in zip(cycle(short), long))


def shortest(long):
    """
    >>> shortest("ovyvoovy")
    5
    >>> shortest("o??v???y")
    5
    >>> shortest("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r")
    16
    """

    for length in range(1, len(long) + 1):
        candidate = ""

        for i in range(length):
            for j in range(i, len(long), length):
                if long[j] != "?":
                    candidate += long[j]
                    break
            else:
                candidate += "?"

        if produces(candidate, long):
            return len(candidate)

    raise ValueError(f"Can't match {long}")


def part1(data):
    """
    >>> part1(read_input())
    7754
    """

    return sum(shortest(long) for long in data)


def part2(data):
    """
    >>> part2(read_input())
    1526
    """

    return shortest("".join(data))


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
