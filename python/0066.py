"""
Project Euler Problem 66: Diophantine Equation
https://projecteuler.net/problem=66

For x^2 - D y^2 = 1, find the D <= 1000 whose minimal solution has the
largest x.

Answer: 661
"""
from math import isqrt


def pell_fundamental_x(d: int) -> int:
    """Continued-fraction expansion of sqrt(d); convergents h/k hit the
    fundamental Pell solution when h^2 - d k^2 = 1."""
    a0 = isqrt(d)
    m, den, a = 0, 1, a0
    h_prev, h = 1, a0
    k_prev, k = 0, 1
    while h * h - d * k * k != 1:
        m = den * a - m
        den = (d - m * m) // den
        a = (a0 + m) // den
        h_prev, h = h, a * h + h_prev
        k_prev, k = k, a * k + k_prev
    return h


def largest_fundamental_d(limit: int) -> int:
    best_d, best_x = 0, 0
    for d in range(2, limit + 1):
        if isqrt(d) ** 2 == d:
            continue
        x = pell_fundamental_x(d)
        if x > best_x:
            best_d, best_x = d, x
    return best_d


if __name__ == "__main__":
    print(largest_fundamental_d(1000))
