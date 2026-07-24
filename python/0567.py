"""
Project Euler Problem 567: Reciprocal Games I
https://projecteuler.net/problem=567

Find S(123456789), rounded to eight decimal places.

Answer: 75.44817535
"""

from math import comb, ldexp, log

EULER_GAMMA = 0.577215664901532860606512090082402431


def harmonic(n):
    if n < 1_000_000:
        return sum(1 / k for k in range(1, n + 1))
    inverse = 1 / n
    squared = inverse * inverse
    return (
        log(n)
        + EULER_GAMMA
        + inverse / 2
        - squared / 12
        + squared**2 / 120
        - squared**3 / 252
    )


def game_a(n):
    if n <= 200:
        return sum(comb(n, k) * ldexp(1.0, -n) / k for k in range(1, n + 1))
    result = sum(ldexp(1.0, -j) / (n - j) for j in range(81))
    return result - ldexp(harmonic(n), -n)


def game_b(n):
    if n <= 200:
        return sum(1 / (k * comb(n, k)) for k in range(1, n + 1))
    inverse, edge = 1.0, 1.0
    for k in range(1, 26):
        inverse *= k / (n - k)
        edge += inverse
    return 2 * edge / n


def reciprocal_game_sum(n):
    geometric = log(2) if n > 60 else sum(ldexp(1.0, -k) / k for k in range(1, n + 1))
    return (
        4 * harmonic(n)
        - 2 * geometric
        - game_a(n)
        - game_b(n)
    )


if __name__ == "__main__":
    assert f"{game_a(6):.8f}" == "0.39505208"
    assert f"{game_b(6):.8f}" == "0.43333333"
    assert f"{reciprocal_game_sum(6):.8f}" == "7.58932292"
    print(f"{reciprocal_game_sum(123456789):.8f}")
