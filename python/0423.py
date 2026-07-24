"""
Project Euler Problem 423: Consecutive Die Throws
https://projecteuler.net/problem=423

Find S(50,000,000) modulo 1,000,000,007.

Answer: 653972374
"""

from math import comb

import numpy as np
from numba import njit


MODULUS = 1_000_000_007


@njit
def modular_power(base: int, exponent: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % MODULUS
        base = base * base % MODULUS
        exponent //= 2
    return result


@njit
def odd_prime_flags(limit: int):
    flags = np.ones(limit // 2 + 1, dtype=np.uint8)
    flags[0] = 0
    for prime in range(3, int(limit ** 0.5) + 1, 2):
        if flags[prime // 2]:
            for multiple in range(
                prime * prime, limit + 1, 2 * prime
            ):
                flags[multiple // 2] = 0
    return flags


@njit(cache=True)
def consecutive_throw_sum(limit: int) -> int:
    if limit == 1:
        return 6
    primes = odd_prime_flags(limit)
    prime_count = 1
    for value in primes:
        prime_count += value
    difference = limit - prime_count
    maximum_inverse = max(
        difference, prime_count + 1
    ) + 2
    inverses = np.zeros(
        maximum_inverse + 1, dtype=np.uint32
    )
    inverses[1] = 1
    for number in range(2, maximum_inverse + 1):
        inverses[number] = (
            MODULUS
            - MODULUS // number
            * np.int64(inverses[MODULUS % number])
            % MODULUS
        )
    inverse_five = modular_power(5, MODULUS - 2)
    allowed = 36
    boundary = 6
    prime_count = 1
    difference = 1
    result = 42
    if limit == 2:
        return result
    length = 2
    while length <= limit - 2:
        odd_length = length + 1
        if primes[odd_length // 2]:
            extra = (
                boundary * inverse_five % MODULUS
                * (difference - 1) % MODULUS
                * np.int64(inverses[prime_count + 1])
                % MODULUS
            )
            next_allowed = (
                6 * allowed + 5 * extra
            ) % MODULUS
            next_boundary = (
                boundary + 5 * extra
            ) % MODULUS
            next_prime_count = prime_count + 1
            next_difference = difference
        else:
            next_allowed = (
                6 * allowed - boundary
            ) % MODULUS
            next_boundary = (
                boundary * 5 % MODULUS * length
                % MODULUS
                * np.int64(inverses[difference])
                % MODULUS
            )
            next_prime_count = prime_count
            next_difference = difference + 1
        result = (result + next_allowed) % MODULUS
        even_allowed = (
            6 * next_allowed - next_boundary
        ) % MODULUS
        even_boundary = (
            next_boundary * 5 % MODULUS * odd_length
            % MODULUS
            * np.int64(inverses[next_difference])
            % MODULUS
        )
        result = (result + even_allowed) % MODULUS
        allowed = even_allowed
        boundary = even_boundary
        prime_count = next_prime_count
        difference = next_difference + 1
        length += 2
    if length == limit - 1:
        final_length = limit
        if final_length % 2 == 0:
            allowed = (6 * allowed - boundary) % MODULUS
        elif primes[final_length // 2]:
            extra = (
                boundary * inverse_five % MODULUS
                * (difference - 1) % MODULUS
                * np.int64(inverses[prime_count + 1])
                % MODULUS
            )
            allowed = (
                6 * allowed + 5 * extra
            ) % MODULUS
        else:
            allowed = (6 * allowed - boundary) % MODULUS
        result = (result + allowed) % MODULUS
    return result


def small_prime_count(number: int) -> int:
    return sum(
        all(value % divisor for divisor in range(
            2, int(value ** 0.5) + 1
        ))
        for value in range(2, number + 1)
    )


def exact_count(length: int) -> int:
    maximum_matches = min(
        small_prime_count(length), length - 1
    )
    return sum(
        6 * 5 ** (length - matches - 1)
        * comb(length - 1, matches)
        for matches in range(maximum_matches + 1)
    )


if __name__ == "__main__":
    assert exact_count(3) == 216
    assert exact_count(4) == 1290
    assert exact_count(11) == 361912500
    assert exact_count(24) == 4727547363281250000
    assert consecutive_throw_sum(50) == 832833871
    print(consecutive_throw_sum(50_000_000))
