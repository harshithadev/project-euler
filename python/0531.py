"""
Project Euler Problem 531: Chinese Leftovers
https://projecteuler.net/problem=531

Find the requested CRT sum for 1000000 <= n < m < 1005000.

Answer: 4515432351156203105
"""

import numpy as np
from numba import njit


@njit(cache=True)
def totients(limit):
    values = np.arange(limit + 1, dtype=np.int64)
    for prime in range(2, limit + 1):
        if values[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                values[multiple] -= values[multiple] // prime
    return values


@njit(cache=True)
def extended_gcd(first, second):
    old_remainder, remainder = first, second
    old_coefficient, coefficient = 1, 0
    while remainder:
        quotient = old_remainder // remainder
        old_remainder, remainder = (
            remainder,
            old_remainder - quotient * remainder,
        )
        old_coefficient, coefficient = (
            coefficient,
            old_coefficient - quotient * coefficient,
        )
    other_coefficient = (
        (old_remainder - old_coefficient * first) // second
    )
    return old_remainder, old_coefficient, other_coefficient


@njit(cache=True)
def chinese_sum(start, end):
    phi = totients(end)
    total = 0
    for first in range(start, end):
        for second in range(first + 1, end):
            divisor, first_coefficient, second_coefficient = extended_gcd(
                first, second
            )
            if phi[first] % divisor != phi[second] % divisor:
                continue
            modulus = first * second // divisor
            solution = (
                phi[first] * second_coefficient * second
                + phi[second] * first_coefficient * first
            ) // divisor
            total += solution % modulus
    return total


if __name__ == "__main__":
    print(chinese_sum(1_000_000, 1_005_000))
