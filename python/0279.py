"""
Project Euler Problem 279: Triangles with Integral Sides and an Integral Angle
https://projecteuler.net/problem=279

Count integer-sided triangles of perimeter at most 10^8 with an integer angle.

Answer: 416577688
"""
from math import isqrt

from numba import njit


@njit
def _gcd(left: int, right: int) -> int:
    while right:
        left, right = right, left % right
    return left


@njit
def _right_triangle_count(limit: int, maximum_m: int) -> int:
    total = 0
    for m in range(2, maximum_m + 1):
        for n in range(1 + (m & 1), m, 2):
            if _gcd(m, n) != 1:
                continue
            perimeter = 2 * m * (m + n)
            if perimeter > limit:
                break
            total += limit // perimeter
    return total


@njit
def _sixty_degree_count(limit: int, maximum_m: int) -> int:
    total = 0
    for m in range(2, maximum_m + 1):
        for n in range(1, m // 2 + 1):
            if _gcd(m, n) != 1:
                continue
            a = m * m - m * n + n * n
            b = 2 * m * n - n * n
            c = m * m - n * n
            perimeter = a + b + c
            if a % 3 == 0 and b % 3 == 0 and c % 3 == 0:
                perimeter //= 3
            if perimeter <= limit:
                total += limit // perimeter
    return total


@njit
def _one_twenty_degree_count(limit: int, maximum_m: int) -> int:
    total = 0
    for m in range(2, maximum_m + 1):
        for n in range(1, m // 2 + 1):
            if _gcd(m, n) != 1:
                continue
            a = m * m + m * n + n * n
            b = 2 * m * n + n * n
            c = m * m - n * n
            if b > c:
                break
            perimeter = a + b + c
            if a % 3 == 0 and b % 3 == 0 and c % 3 == 0:
                perimeter //= 3
            if perimeter <= limit:
                total += limit // perimeter
    return total


def integral_angle_triangle_count(limit: int) -> int:
    # The rational cosine theorem restricts an integral angle to 60, 90 or
    # 120 degrees.  The three loops enumerate the corresponding primitive
    # parametrisations; floor(limit/perimeter) includes all their scalings.
    maximum_m = isqrt(3 * limit // 2) + 2
    return (
        _right_triangle_count(limit, isqrt(limit // 2) + 1)
        + _sixty_degree_count(limit, maximum_m)
        + _one_twenty_degree_count(limit, maximum_m)
    )


if __name__ == "__main__":
    print(integral_angle_triangle_count(100_000_000))
