"""
Project Euler Problem 427: n-sequences
https://projecteuler.net/problem=427

Find f(7,500,000) modulo 1,000,000,009.

Answer: 97138867
"""

from itertools import product

import numpy as np
from numba import njit


MODULUS = 1_000_000_009


@njit
def modular_power(base: int, exponent: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % MODULUS
        base = base * base % MODULUS
        exponent //= 2
    return result


@njit(cache=True)
def sequence_sum(size: int) -> int:
    """
    Count sequences with longest run below k, summed over k.

    If h_m(k) counts suitable prefixes with a sentinel correction, then
    h_m = n*h_(m-1) + (1-n)*h_(m-k). Expanding this recurrence gives a
    binomial sum that can be evaluated for all k in O(n log n).
    """
    n = size
    factorial = np.empty(n + 1, dtype=np.int64)
    inverse_factorial = np.empty(n + 1, dtype=np.int64)
    weighted_difference = np.empty(n + 1, dtype=np.int64)
    factorial[0] = 1
    for value in range(1, n + 1):
        factorial[value] = factorial[value - 1] * value % MODULUS
    inverse_factorial[n] = modular_power(
        factorial[n], MODULUS - 2
    )
    for value in range(n, 0, -1):
        inverse_factorial[value - 1] = (
            inverse_factorial[value] * value % MODULUS
        )

    power_n = 1
    power_difference = 1
    difference = (1 - n) % MODULUS
    for value in range(n + 1):
        if value:
            power_n = power_n * n % MODULUS
            power_difference = (
                power_difference * difference % MODULUS
            )
        inverse = inverse_factorial[value]
        inverse_factorial[value] = power_n * inverse % MODULUS
        weighted_difference[value] = (
            power_difference * inverse % MODULUS
        )

    below_sum = 0
    for run_limit in range(2, n + 1):
        quotient = n // run_limit
        remaining = n
        index = n
        decrement = run_limit - 1
        count = 0
        for term in range(quotient):
            weight = weighted_difference[term]
            count += (
                factorial[index]
                * inverse_factorial[remaining]
                % MODULUS
                * weight
                % MODULUS
            )
            count -= (
                factorial[index - run_limit]
                * inverse_factorial[remaining - run_limit]
                % MODULUS
                * weight
                % MODULUS
            )
            remaining -= run_limit
            index -= decrement
        count += (
            factorial[index]
            * inverse_factorial[remaining]
            % MODULUS
            * weighted_difference[quotient]
            % MODULUS
        )
        below_sum = (below_sum + count) % MODULUS
    return (
        modular_power(n, n + 1) - below_sum
    ) % MODULUS


def brute_force(size: int) -> int:
    total = 0
    for sequence in product(range(size), repeat=size):
        longest = current = 1
        for index in range(1, size):
            if sequence[index] == sequence[index - 1]:
                current += 1
                longest = max(longest, current)
            else:
                current = 1
        total += longest
    return total


if __name__ == "__main__":
    assert brute_force(3) == 45
    assert brute_force(7) == 1403689
    print(sequence_sum(7_500_000))
