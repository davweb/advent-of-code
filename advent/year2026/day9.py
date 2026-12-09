# -*- coding: utf-8 -*-


def read_input(filename='input/2026/day9-input.txt'):
    board = {}

    with open(filename, encoding='utf8') as file:
        for y, line in enumerate(file.readlines()):
            for x, c in enumerate(line.strip()):
                board[(x, y)] = c

    return board


def find_neighbours(board, point, possible):
    x, y = point

    left = board.get((x - 1, y), 'X')
    right = board.get((x + 1, y), 'X')
    up = board.get((x, y - 1), 'X')
    down = board.get((x, y + 1), 'X')

    result = ''

    if (possible and left == '.') or left in ('F', 'L', '-'):
        result += 'L'
    if (possible and right == '.') or right in ('7', 'J', '-'):
        result += 'R'
    if (possible and up == '.') or up in ('F', '7', '|'):
        result += 'U'
    if (possible and down == '.') or down in ('L', 'J', '|'):
        result += 'D'

    return result


def possible_pieces(board, point):
    if board[point] != '.':
        raise ValueError()

    for possible in (False, True):
        neighbours = find_neighbours(board, point, possible)
        result = []

        if 'L' in neighbours and 'R' in neighbours:
            result.append('-')
        if 'L' in neighbours and 'U' in neighbours:
            result.append('J')
        if 'L' in neighbours and 'D' in neighbours:
            result.append('7')
        if 'R' in neighbours and 'U' in neighbours:
            result.append('L')
        if 'R' in neighbours and 'D' in neighbours:
            result.append('F')
        if 'U' in neighbours and 'D' in neighbours:
            result.append('|')

        if len(result) > 0:
            break
    return result


def print_time(point, value):
    """
    >>> print_time((9, 7), '.')
    0
    >>> print_time((0, 0), 'L')
    11
    >>> print_time((2, 25), 'J')
    26338
    """

    match value:
        case '|':
            cost = 2
        case '-':
            cost = 3
        case 'F':
            cost = 5
        case '7':
            cost = 7
        case 'L':
            cost = 11
        case 'J':
            cost = 13
        case '.' | '#':
            cost = 0
        case _:
            raise ValueError(value)
    
    x, y = point
    factor = 1 + x * 1000 + y
    return cost * factor


def connect_tracks(board):
    max_x = max(x for x, _ in board)
    max_y = max(y for _, y in board)

    board[(0, 0)] = 'F'
    board[(max_x, 0)] = '7'
    board[(0, max_y)] = 'L'
    board[(max_x, max_y)] = 'J'

    previous = len(board)

    while True:
        remaining = [p for p, v in board.items() if v == '.']
        if len(remaining) == previous:
            break
        previous = len(remaining)

        for p in remaining:
            possible = possible_pieces(board, p)
            if len(possible) == 1:
                board[p] = possible[0]


def part1(board):
    """
    >>> part1(read_input('input/2026/day9-sample.txt'))
    1853455
    >>> part1(read_input())
    7917708420
    """

    connect_tracks(board)
    return sum(print_time(*i) for i in board.items())


def part2(board):
    """
    >>> part2(read_input())
    0
    """

    connect_tracks(board)
    return 0


def main():
    print(part1(read_input('input/2026/day9-sample.txt')))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
