"""
Project Euler Problem 90: Cube Digit Pairs
https://projecteuler.net/problem=90

Count the distinct unordered pairs of six-digit cubes that can display every
square below one hundred, allowing 6 and 9 to be used interchangeably.

Answer: 1217
"""
from itertools import combinations


SQUARES = ((0, 1), (0, 4), (0, 9), (1, 6), (2, 5), (3, 6), (4, 9), (6, 4), (8, 1))


def cube_digit_pair_count() -> int:
    """Enumerate C(10, 6) cube labels and test each unordered pair.  Expanding
    any cube containing 6 or 9 makes the reversible-digit rule explicit."""
    cubes = []
    for digits in combinations(range(10), 6):
        expanded = set(digits)
        if 6 in expanded or 9 in expanded:
            expanded.update((6, 9))
        cubes.append(expanded)

    return sum(
        all(
            (left in first and right in second)
            or (left in second and right in first)
            for left, right in SQUARES
        )
        for i, first in enumerate(cubes)
        for second in cubes[i:]
    )


if __name__ == "__main__":
    print(cube_digit_pair_count())
