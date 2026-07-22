"""
Project Euler Problem 228: Minkowski Sums
https://projecteuler.net/problem=228

Count the sides of S_1864 + S_1865 + ... + S_1909.

Answer: 86226
"""
from fractions import Fraction


def minkowski_sum_sides(first: int, last: int) -> int:
    """The sum contains one edge for each distinct reduced edge direction."""
    directions = {
        Fraction(edge, sides)
        for sides in range(first, last + 1)
        for edge in range(sides)
    }
    return len(directions)


if __name__ == "__main__":
    print(minkowski_sum_sides(1864, 1909))
