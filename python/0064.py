"""
Project Euler Problem 64: Odd Period Square Roots
https://projecteuler.net/problem=64

How many continued fractions of sqrt(N) for N <= 10000 have an odd period?

Answer: 1322
"""
from math import isqrt


def odd_period_count(limit: int) -> int:
    """Standard continued-fraction expansion of sqrt(n): iterate the triple
    (m, d, a); the period ends when a = 2*a0."""
    count = 0
    for n in range(2, limit + 1):
        a0 = isqrt(n)
        if a0 * a0 == n:
            continue
        m, d, a = 0, 1, a0
        period = 0
        while a != 2 * a0:
            m = d * a - m
            d = (n - m * m) // d
            a = (a0 + m) // d
            period += 1
        if period % 2 == 1:
            count += 1
    return count


if __name__ == "__main__":
    print(odd_period_count(10_000))
