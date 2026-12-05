# -*- coding: utf-8 -*-

import re
from itertools import product

PATTERN = re.compile(r'[^[\] ]+')


def read_input(filename='input/2026/day5-input.txt'):
    with open(filename, encoding='utf8') as file:
        return list(PATTERN.findall(file.read()))


def press(button, value):
    """
    >>> press("/2", 12)
    6
    >>> press('*8', 3)
    24
    >>> press('3', 5)
    53
    >>> press('oct', 83)
    123
    >>> press('bksp', 83)
    8
    >>> press('3->5', 303)
    505
    >>> press('*2', 8192)
    8192
    """

    if button.startswith('/'):
        new_value = value // int(button[1:])

    elif button.startswith('*'):
        new_value = value * int(button[1:])

    elif button == 'oct':
        new_value = int(format(value, 'o'))

    elif button == 'bksp':
        new_value = value // 10

    elif '->' in button:
        new_value = int(str(value).replace(*button.split('->')))

    elif button.isdigit():
        new_value = value * 10 + int(button)

    else:
        raise ValueError(f"Unknown button {button}")

    return value if new_value > 9999 else new_value


def part1(buttons):
    """
    >>> part1(["9","*9","/2","1->9","oct","bksp"])
    4268
    >>> part1(read_input())
    18827
    """

    values = {0}

    for _ in range(3):
        values.update(press(button, value) for button, value in product(buttons, values))

    return sum(values)


def part2(buttons):
    """
    >>> part2(["9","*9","/2","1->9","oct","bksp"])
    35332647
    >>> part2(read_input())
    40752998
    """

    values = {0}
    old_length = -1

    while old_length != len(values):
        old_length = len(values)
        values.update(press(button, value) for button, value in product(buttons, values))

    return sum(values)


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
