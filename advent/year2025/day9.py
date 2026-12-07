# -*- coding: utf-8 -*-
# pylint: disable=too-few-public-methods

from collections import namedtuple
from itertools import combinations, product


def read_input(filename='input/2025/day9-input.txt'):
    with open(filename, encoding='utf8') as file:
        return [Point(*(int(i) for i in line.split(','))) for line in file.readlines()]


Point = namedtuple('Point', ['x', 'y'])


def contains_range(haystack, needle):
    """
    >>> haystack = range(1,10)
    >>> needle = range (2,5)
    >>> contains_range(haystack, needle)
    True
    >>> contains_range(haystack, haystack)
    True
    >>> contains_range(needle, haystack)
    False
    """

    return haystack.start <= needle.start and haystack.stop >= needle.stop


def crosses_range(longer, shorter):
    """
    >>> haystack = range(1,10)
    >>> needle = range (2,5)
    >>> edge = range(1,5)
    >>> crosses_range(haystack, needle)
    True
    >>> crosses_range(haystack, haystack)
    False
    >>> crosses_range(haystack, edge)
    False
    """

    return longer.start < shorter.start and longer.stop > shorter.stop


class Edge:
    """
    >>> Edge(Point(1, 1), Point(1, 1))
    Traceback (most recent call last):
    ValueError: Points are the same Point(x=1, y=1)
    >>> Edge(Point(1, 1), Point(2, 2))
    Traceback (most recent call last):
    ValueError: Points don't align
    """

    def __init__(self, one, two):
        if one.x == two.x:
            if one.y == two.y:
                raise ValueError("Points are the same " + repr(one))
            self.vertical = True
        else:
            if one.y != two.y:
                raise ValueError("Points don't align")
            self.vertical = False

        self.x_range = range(min(one.x, two.x), max(one.x, two.x) + 1)
        self.y_range = range(min(one.y, two.y), max(one.y, two.y) + 1)

    def __contains__(self, point):
        """
        >>> v2 = Edge(Point(2, 10), Point(2, 1))
        >>> Point(2, 5) in v2
        True
        >>> Point(2, 1) in v2
        True
        >>> Point(2, 10) in v2
        True
        >>> Point(2, 11) in v2
        False
        >>> Point(0, 5) in v2
        False
        """

        return point.x in self.x_range and point.y in self.y_range

    def crosses(self, other):
        """
        >>> v1 = Edge(Point(1,1),Point(1,3))
        >>> h1 = Edge(Point(0,2),Point(4,2))
        >>> v2 = Edge(Point(0,2), Point(0,3))
        >>> v3 = Edge(Point(1,2), Point(1,3))
        >>> h2 = Edge(Point(2,2), Point(3,2))
        >>> h1.crosses(v2)
        False
        >>> v1.crosses(h1)
        True
        >>> h1.crosses(v1)
        True
        >>> v2.crosses(h1)
        False
        >>> v3.crosses(h1)
        False
        >>> h1.crosses(v3)
        True
        >>> h1.crosses(h2)
        True
        >>> h2.crosses(h1)
        False
        """

        return contains_range(other.x_range, self.x_range) and crosses_range(self.y_range, other.y_range) \
            or contains_range(other.y_range, self.y_range) and crosses_range(self.x_range, other.x_range)

    def __repr__(self):
        return f"Edge({repr(self.x_range)},{repr(self.y_range)})"


class Polygon:
    """
    >>> p = Polygon([Point(1,1), Point(1,3), Point(3,3), Point(3,1)])
    """

    def __init__(self, points):
        self.points = points
        self.edges = []

        for first, second in zip(points, points[1:] + points[:1]):
            self.edges.append(Edge(first, second))

        self.min_x = min(point.x for point in points) - 2
        self.max_x = max(point.x for point in points) + 2

    def __contains__(self, item):
        if isinstance(item, Point):
            return self._contains_point(item)

        if isinstance(item, Polygon):
            return self._contains_polygon(item)

        raise ValueError()

    def _contains_point(self, point):
        """
        >>> r = Polygon([Point(1,1), Point(5,1), Point(5,3), Point(3,3), Point(3,5), Point(1,5)])
        >>> Point(2,3) in r
        True
        >>> p = Polygon([Point(1,1), Point(1,3), Point(3,3), Point(3,1)])
        >>> Point(2,2) in p
        True
        >>> Point(0,0) in p
        False
        >>> Point(1,1) in p
        True
        >>> q = Polygon([Point(1,1), Point(5,1), Point(5,3), Point(3,3), Point(3,5), Point(1,5)])
        >>> Point(1,1) in q
        True
        >>> Point(3,3) in q
        True
        >>> Point(0,3) in q
        False
        """

        if any(point in edge for edge in self.edges):
            return True

        for limit_x in (self.max_x, self.min_x):
            ray = Edge(point, Point(limit_x, point.y))
            crossings = [edge for edge in self.edges if ray.crosses(edge)]

            # If we skim a horizontal edge we can't count crossings to see if
            # we're in the polygon
            if all(c.vertical for c in crossings):
                return len(crossings) % 2 == 1

        raise ValueError("no horizontal rays that don't skim edges")

    def _contains_polygon(self, polygon):
        """
        >>> p = Polygon([Point(1,1), Point(5,1), Point(5,3), Point(3,3), Point(3,5), Point(1,5)])
        >>> q = Rectangle([Point(1,1), Point(5,3)])
        >>> q in p
        True
        >>> p in q
        False
        """

        if any(point not in self for point in polygon.points):
            return False

        for other, this in product(polygon.edges, self.edges):
            if this.crosses(other) and other.crosses(this):
                return False

        return True


class Rectangle(Polygon):
    """
    >>> Rectangle([(1, 1), (2, 2)]).area
    4
    >>> Rectangle([(0, 0), (1, 2)]).area
    6
    >>> Rectangle([(7, 1), (-1, 9)]).area
    81
    >>> Rectangle([(2, 3), (7, 3)]).area
    6
    """

    def __init__(self, corners):
        left = min(x for (x, _) in corners)
        right = max(x for (x, _) in corners)
        top = min(y for (_, y) in corners)
        bottom = max(y for (_, y) in corners)
        self.area = (right - left + 1) * (bottom - top + 1)
        if left == right or top == bottom:
            points = [Point(left, top), Point(right, bottom)]
        else:
            points = [
                Point(left, top), Point(right, top), Point(right, bottom), Point(left, bottom)
            ]
        super().__init__(points)


def part1(tiles):
    """
    >>> part1(read_input('input/2025/day9-sample.txt'))
    50
    >>> part1(read_input())
    4746238001
    """

    return max(Rectangle(pair).area for pair in combinations(tiles, 2))


def part2(tiles):
    """
    >>> part2(read_input('input/2025/day9-sample.txt'))
    24
    >>> part2(read_input())
    1552139370
    """

    cinema = Polygon(tiles)
    rectangles = sorted((Rectangle(pair) for pair in combinations(tiles, 2)), reverse=True, key=lambda r: r.area)

    for r in rectangles:
        if r in cinema:
            return r.area

    raise ValueError()


def main():
    print(part1(read_input()))
    print(part2(read_input()))


if __name__ == "__main__":
    main()
