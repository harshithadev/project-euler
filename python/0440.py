"""
Project Euler Problem 440: GCD and Tiling
https://projecteuler.net/problem=440

Find S(2000) modulo 987,898,789.

Answer: 970746056
"""

from math import gcd

import numpy as np
from numba import njit


MODULUS = 987_898_789


@njit
def pair_product(a0, a1, b0, b1):
    previous_b = (b1 - 10 * b0) % MODULUS
    return (
        (a1 * b0 + a0 * previous_b) % MODULUS,
        (a1 * b1 + a0 * b0) % MODULUS,
    )


@njit
def pair_power(base0, base1, exponent):
    result0, result1 = 0, 1
    while exponent:
        if exponent & 1:
            result0, result1 = pair_product(
                result0, result1, base0, base1
            )
        base0, base1 = pair_product(
            base0, base1, base0, base1
        )
        exponent //= 2
    return result0, result1


@njit(cache=True)
def gcd_tiling_sum(limit: int) -> int:
    mobius = np.zeros(limit + 1, dtype=np.int8)
    composite = np.zeros(limit + 1, dtype=np.uint8)
    primes = np.empty(limit + 1, dtype=np.int32)
    prime_count = 0
    mobius[1] = 1
    for number in range(2, limit + 1):
        if not composite[number]:
            primes[prime_count] = number
            prime_count += 1
            mobius[number] = -1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > limit:
                break
            composite[product] = 1
            if number % prime == 0:
                break
            mobius[product] = -mobius[number]

    coprime_odd = np.zeros(limit + 1, dtype=np.int64)
    for size in range(1, limit + 1):
        count = 0
        for divisor in range(1, size + 1, 2):
            if mobius[divisor]:
                odd_multiples = (size // divisor + 1) // 2
                count += (
                    mobius[divisor]
                    * odd_multiples * odd_multiples
                )
        coprime_odd[size] = count
    pair_counts = np.zeros(limit + 1, dtype=np.int64)
    special_pairs = 0
    for common in range(1, limit + 1):
        pair_counts[common] = coprime_odd[limit // common]
        special_pairs += pair_counts[common]
    remaining_pairs = limit * limit - special_pairs

    lucas = np.zeros(limit + 2, dtype=np.int64)
    lucas[1] = 1
    for index in range(2, limit + 2):
        lucas[index] = (
            10 * lucas[index - 1] + lucas[index - 2]
        ) % MODULUS

    answer = 0
    for base in range(1, limit + 1):
        current0, current1 = lucas[base], lucas[base + 1]
        small_gcd = 10 if base & 1 else 1
        contribution = remaining_pairs * small_gcd % MODULUS
        for common in range(1, limit + 1):
            contribution = (
                contribution
                + pair_counts[common] * current1
            ) % MODULUS
            current0, current1 = pair_power(
                current0, current1, base
            )
        answer = (answer + contribution) % MODULUS
    return answer


def brute_force(limit: int) -> int:
    maximum = limit**limit
    tilings = [1, 10]
    for _ in range(2, maximum + 1):
        tilings.append(10 * tilings[-1] + tilings[-2])
    return sum(
        gcd(tilings[base**first], tilings[base**second])
        for first in range(1, limit + 1)
        for second in range(1, limit + 1)
        for base in range(1, limit + 1)
    )


if __name__ == "__main__":
    assert brute_force(2) == 10444
    assert brute_force(3) == 1292115238446807016106539989
    assert brute_force(4) % MODULUS == 670616280
    print(gcd_tiling_sum(2000))
