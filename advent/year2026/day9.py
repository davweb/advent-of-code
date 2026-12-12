# -*- coding: utf-8 -*-


def read_input(filename='input/2026/day9-input.txt'):
    board = {}

    with open(filename, encoding='utf8') as file:
        for y, line in enumerate(file.readlines()):
            for x, c in enumerate(line.strip()):
                board[(x, y)] = c

    return board


def find_neighbours(board, point, possible):
    """
    Returns the adjacent squares this board can connect to. If possible = True
    consider open squares as connectable
    """

    x, y = point

    left = board.get((x - 1, y), 'X')
    right = board.get((x + 1, y), 'X')
    up = board.get((x, y - 1), 'X')
    down = board.get((x, y + 1), 'X')

    result = ''
    current = board[point]

    if current in '.J7-' and ((possible and left == '.') or left in ('F', 'L', '-')):
        result += 'L'
    if current in '.FL-' and ((possible and right == '.') or right in ('7', 'J', '-')):
        result += 'R'
    if current in '.JL|' and ((possible and up == '.') or up in ('F', '7', '|')):
        result += 'U'
    if current in '.F7|' and ((possible and down == '.') or down in ('L', 'J', '|')):
        result += 'D'

    return result


def possible_pieces(board, point):
    """
    Returns the list of pieces that can be put in a square based on its
    neighbours
    """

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
    Calculates the print cost for a square on the board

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
    """
    Connects the tracks which can be inferred from their neighbours
    """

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


def first_connectable_piece(board):
    for p, v in board.items():
        if v in ('.', '#'):
            continue
        for c in connected_pieces(board, p, True):
            if board[c] == '.':
                return c
    return None


def connected_pieces(board, point, possible=False):
    x, y = point
    result = []

    for c in find_neighbours(board, point, possible):
        match c:
            case 'U':
                result.append((x, y - 1))
            case 'D':
                result.append((x, y + 1))
            case 'L':
                result.append((x - 1, y))
            case 'R':
                result.append((x + 1, y))

    return result


def in_loop(board, point):
    """
    Returns the size of loop a piece is in or None
    """

    current = point
    previous = None
    count = 0

    while True:
        next_pieces = connected_pieces(board, current)

        if len(next_pieces) != 2:
            return (current, None)

        next_piece = next_pieces[1] if next_pieces[0] == previous else next_pieces[0]
        previous = current
        current = next_piece
        count += 1
        if current == point:
            return (None, count)


def fill_board(board):
    piece_count = sum(1 for v in board.values() if v not in ('.', '#'))
    unconnected_point = first_connectable_piece(board)
    stack = [[(unconnected_point, p) for p in possible_pieces(board, unconnected_point)]]

    while True:
        while len(stack[-1]) == 0:
            stack.pop()
            failed_point, _ = stack[-1].pop()
            board[failed_point] = '.'
            piece_count -= 1

        point, piece = stack[-1][-1]
        board[point] = piece
        piece_count += 1

        next_pieces = connected_pieces(board, point, True)

        if board[next_pieces[0]] == '.':
            next_location = next_pieces[0]
        elif board[next_pieces[1]] == '.':
            next_location = next_pieces[1]
        else:
            trail_end, loop_size = in_loop(board, point)

            if loop_size is not None:
                if loop_size == piece_count:
                    return
                board[point] = '.'
                piece_count -= 1
                stack[-1].pop()
                continue

            next_pieces = connected_pieces(board, trail_end, True)

            if board[next_pieces[0]] == '.':
                next_location = next_pieces[0]
            elif len(next_pieces) > 1 and board[next_pieces[1]] == '.':
                next_location = next_pieces[1]
            else:
                board[point] = '.'
                piece_count -= 1
                stack[-1].pop()
                continue

        if next_location is None:
            stack[-1].pop()
            board[point] = '.'
            piece_count -= 1
            continue

        stack.append([(next_location, p) for p in possible_pieces(board, next_location)])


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
    >>> part2(read_input('input/2026/day9-sample.txt'))
    2663193
    """

    connect_tracks(board)
    fill_board(board)
    return sum(print_time(*i) for i in board.items())


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
