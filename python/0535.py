"""
Project Euler Problem 535: Fractal Sequence
https://projecteuler.net/problem=535

Find the last nine digits of T(10^18).

Answer: 611778217
"""

from functools import cache
from math import isqrt


def sum_floor_square_roots(n):
    root = isqrt(n)
    complete = root - 1
    return (
        2 * complete * (complete + 1) * (2 * complete + 1) // 6
        + complete * (complete + 1) // 2
        + root * (n - root * root + 1)
    )


@cache
def non_circled_count(n):
    if n <= 1:
        return 0
    low, high = 0, n
    while low + 1 < high:
        middle = (low + high) // 2
        if middle + square_root_sum(middle) <= n:
            low = middle
        else:
            high = middle
    return low


@cache
def square_root_sum(n):
    if n == 0:
        return 0
    old = non_circled_count(n)
    return square_root_sum(old) + sum_floor_square_roots(n - old)


@cache
def sequence_sum(n):
    if n == 0:
        return 0
    old = non_circled_count(n)
    new = n - old
    return sequence_sum(old) + new * (new + 1) // 2


if __name__ == "__main__":
    assert sequence_sum(20) == 86
    assert sequence_sum(1000) == 364089
    assert sequence_sum(10**9) == 498676527978348241
    print(f"{sequence_sum(10**18) % 10**9:09d}")
