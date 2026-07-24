"""
Project Euler Problem 407: Idempotents
https://projecteuler.net/problem=407

Find sum(M(n)) for 1 <= n <= 10^7.

Answer: 39782849136421
"""

import numpy as np
from numba import njit


@njit
def modular_inverse(number: int, modulus: int) -> int:
    old_remainder, remainder = number, modulus
    old_coefficient, coefficient = 1, 0
    while remainder:
        quotient = old_remainder // remainder
        old_remainder, remainder = (
            remainder, old_remainder - quotient * remainder
        )
        old_coefficient, coefficient = (
            coefficient,
            old_coefficient - quotient * coefficient,
        )
    return old_coefficient % modulus


@njit
def smallest_prime_factors(limit: int):
    factors = np.arange(limit + 1, dtype=np.int32)
    for prime in range(2, int(limit ** 0.5) + 1):
        if factors[prime] == prime:
            for multiple in range(
                prime * prime, limit + 1, prime
            ):
                if factors[multiple] == multiple:
                    factors[multiple] = prime
    return factors


@njit(cache=True)
def idempotent_sum(limit: int) -> int:
    factors = smallest_prime_factors(limit)
    prime_powers = np.empty(16, dtype=np.int64)
    subset_sums = np.empty(256, dtype=np.int64)
    total = 0
    for number in range(2, limit + 1):
        remaining = number
        factor_count = 0
        while remaining > 1:
            prime = factors[remaining]
            prime_power = 1
            while remaining % prime == 0:
                remaining //= prime
                prime_power *= prime
            prime_powers[factor_count] = prime_power
            factor_count += 1
        if factor_count == 1:
            total += 1
            continue
        subset_sums[0] = 0
        subset_count = 1
        smallest_above_one = number
        for factor_index in range(factor_count):
            prime_power = prime_powers[factor_index]
            quotient = number // prime_power
            idempotent = (
                quotient
                * modular_inverse(quotient, prime_power)
            )
            previous_count = subset_count
            for index in range(previous_count):
                value = subset_sums[index] + idempotent
                if value >= number:
                    value -= number
                subset_sums[subset_count] = value
                subset_count += 1
                if 1 < value < smallest_above_one:
                    smallest_above_one = value
        total += number + 1 - smallest_above_one
    return total


if __name__ == "__main__":
    assert idempotent_sum(6) == 8
    print(idempotent_sum(10 ** 7))
