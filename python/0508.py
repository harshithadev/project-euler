"""
Project Euler Problem 508: Integers in Base i-1
https://projecteuler.net/problem=508

Find B(10^15) modulo 1000000007.

Answer: 891874596
"""

from functools import lru_cache


MODULUS = 1_000_000_007


def digit_count(real, imaginary):
    count = 0
    while real or imaginary:
        if (real ^ imaginary) & 1:
            real -= 1
            count += 1
        real, imaginary = (
            (imaginary - real) // 2,
            -(real + imaginary) // 2,
        )
    return count


def parity_count(lower, upper, parity):
    first = lower if lower % 2 == parity else lower + 1
    return max(0, (upper - first) // 2 + 1)


def diamond_count(u0, u1, v0, v1):
    return (
        parity_count(u0, u1, 0) * parity_count(v0, v1, 0)
        + parity_count(u0, u1, 1) * parity_count(v0, v1, 1)
    )


@lru_cache(maxsize=None)
def rectangle_sum(x0, x1, y0, y1):
    points = (x1 - x0 + 1) * (y1 - y0 + 1)
    if points <= 4000:
        return sum(
            digit_count(real, imaginary)
            for real in range(x0, x1 + 1)
            for imaginary in range(y0, y1 + 1)
        ) % MODULUS
    result = 0
    for digit in (0, 1):
        bounds = -x1 + digit, -x0 + digit, y0, y1
        result += diamond_sum(*bounds)
        if digit:
            result += diamond_count(*bounds)
    return result % MODULUS


@lru_cache(maxsize=None)
def diamond_sum(u0, u1, v0, v1):
    points = diamond_count(u0, u1, v0, v1)
    if points <= 4000:
        total = 0
        for u in range(u0, u1 + 1):
            for v in range(v0 + ((v0 - u) & 1), v1 + 1, 2):
                total += digit_count((u + v) // 2, (u - v) // 2)
        return total % MODULUS
    result = 0
    for digit in (0, 1):
        x0 = -((v1 - digit) // 2)
        x1 = (digit - v0) // 2
        y0 = -((u1 - digit) // 2)
        y1 = (digit - u0) // 2
        result += rectangle_sum(x0, x1, y0, y1)
        if digit:
            result += (x1 - x0 + 1) * (y1 - y0 + 1)
    return result % MODULUS


def base_sum(limit):
    rectangle_sum.cache_clear()
    diamond_sum.cache_clear()
    return rectangle_sum(-limit, limit, -limit, limit)


if __name__ == "__main__":
    assert digit_count(11, 24) == 9
    assert digit_count(24, -11) == 7
    assert base_sum(500) == 10795060
    print(base_sum(10**15))
