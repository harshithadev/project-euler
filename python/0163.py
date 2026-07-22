"""
Project Euler Problem 163: Cross-hatched Triangles
https://projecteuler.net/problem=163

Count all triangles in the size-36 cross-hatched triangular arrangement.

Answer: 343047
"""
from math import gcd


def cross_hatched_triangles(size: int) -> int:
    """Count triples of supporting lines with three distinct hull intersections.

    Coordinates X=2x and Y=2y/sqrt(3) make all six line families integral.
    """
    lines = []
    lines.extend((0, 1, level) for level in range(size))
    lines.extend((1, -3, 2 * shift) for shift in range(-(size - 1), size))
    lines.extend((1, -1, 2 * shift) for shift in range(size))
    lines.extend((1, 1, 2 * (shift + 1)) for shift in range(size))
    lines.extend((1, 3, 2 * shift) for shift in range(1, 2 * size))
    lines.extend((1, 0, shift) for shift in range(1, 2 * size))

    count = len(lines)
    intersections = [[None] * count for _ in range(count)]
    for first, (a1, b1, c1) in enumerate(lines):
        for second in range(first + 1, count):
            a2, b2, c2 = lines[second]
            denominator = a1 * b2 - a2 * b1
            if denominator == 0:
                continue
            x_numerator = c1 * b2 - c2 * b1
            y_numerator = a1 * c2 - a2 * c1
            if denominator < 0:
                denominator = -denominator
                x_numerator = -x_numerator
                y_numerator = -y_numerator
            if (
                y_numerator < 0
                or y_numerator > x_numerator
                or y_numerator > 2 * size * denominator - x_numerator
            ):
                continue
            common = gcd(gcd(abs(x_numerator), abs(y_numerator)), denominator)
            intersections[first][second] = (
                x_numerator // common,
                y_numerator // common,
                denominator // common,
            )

    total = 0
    for first in range(count):
        from_first = intersections[first]
        for second in range(first + 1, count):
            first_second = from_first[second]
            if first_second is None:
                continue
            from_second = intersections[second]
            for third in range(second + 1, count):
                first_third = from_first[third]
                if (
                    first_third is not None
                    and from_second[third] is not None
                    and first_second != first_third
                ):
                    total += 1
    return total


if __name__ == "__main__":
    print(cross_hatched_triangles(36))
