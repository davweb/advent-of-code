# -*- coding: utf-8 -*-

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
        password += password[2*n:n-1:-1]
        n+=1

    return password[start:end]


def part2(seed, password_start, password_length):
    """
    >>> part2('cdnbhrvq', 1290, 16)
    0
    """

    return 0


def main():
    data = ('cdnbhrvq', 1290, 16)
    print(part1(*data))
    print(part2(*data))


if __name__ == "__main__":
    main()
