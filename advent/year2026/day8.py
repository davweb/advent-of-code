# -*- coding: utf-8 -*-


def get_char(seed, index):
    if index < len(seed):
        return seed[index]

    if index == len(seed):
        return seed[0]

    n = 1
    destination_end = len(seed) + 1
    destination_start = destination_end - n

    while not destination_start <= index < destination_end:
        destination_start += n
        destination_end += n + 1
        n += 1

    source_start = 2 * (n - 1)
    offset = index - destination_start
    return get_char(seed, source_start - offset)


def part1(seed, password_start, password_length):
    """
    >>> part1('abcde', 60, 8)
    'dceacbed'
    >>> part1('cdnbhrvq', 1290, 16)
    'hbcqvrhdnhbnvrhb'
    """

    start = password_start - 1
    end = start + password_length
    password = seed + seed[0]
    n = 1

    while len(password) < end + 1:
        password += password[2 * n:n - 1:-1]
        n += 1

    return password[start:end]


def part2(seed, password_start, password_length):
    """
    >>> part2('abcde', 60, 8)
    'edebcaac'
    >>> part2('cdnbhrvq', 1290, 16)
    'cqvvnbhdncqhrvnb'
    """

    password_start += 100000000000000
    return ''.join(get_char(seed, password_start + i - 1) for i in range(password_length))


def main():
    data = ('cdnbhrvq', 1290, 16)
    print(part1(*data))
    print(part2(*data))


if __name__ == "__main__":
    main()
