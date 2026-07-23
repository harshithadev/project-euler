"""
Project Euler Problem 233: Lattice Points on a Circle
https://projecteuler.net/problem=233

Sum N <= 10^11 for which the circle contains exactly 420 lattice points.

Answer: 271204031455541309
"""
from bisect import bisect_right
from itertools import permutations
from math import isqrt

import numpy as np


EXPONENT_PATTERNS = ((3, 2, 1), (7, 3), (10, 2), (17, 1), (52,))


def primes_one_mod_four(limit: int) -> list[int]:
    sieve = np.ones(limit + 1, dtype=np.bool_)
    sieve[:2] = False
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            sieve[prime * prime::prime] = False
    return [int(prime) for prime in np.flatnonzero(sieve) if prime % 4 == 1]


def integer_root(value: int, exponent: int) -> int:
    root = int(value ** (1 / exponent))
    while (root + 1) ** exponent <= value:
        root += 1
    while root ** exponent > value:
        root -= 1
    return root


def lattice_point_integer_sum(limit: int) -> int:
    base_primes = (5, 13, 17)
    minimum_cores = []
    for pattern in EXPONENT_PATTERNS:
        best = min(
            np.prod([prime ** exponent for prime, exponent in zip(order, pattern)])
            for order in permutations(base_primes[:len(pattern)])
        )
        if best <= limit:
            minimum_cores.append(int(best))
    maximum_multiplier = limit // min(minimum_cores)

    maximum_linear_prime = limit // (5 ** 3 * 13 ** 2)
    primes = primes_one_mod_four(max(maximum_multiplier, maximum_linear_prime))

    neutral = np.ones(maximum_multiplier + 1, dtype=np.bool_)
    for prime in primes:
        if prime > maximum_multiplier:
            break
        neutral[prime::prime] = False
    values = np.arange(maximum_multiplier + 1, dtype=np.int64)
    neutral_prefix_sum = np.cumsum(values * neutral, dtype=np.int64)

    answer = 0

    def enumerate_cores(
        pattern: tuple[int, ...], position: int, core: int, used: tuple[int, ...]
    ) -> None:
        nonlocal answer
        if position == len(pattern):
            answer += core * int(neutral_prefix_sum[limit // core])
            return

        exponent = pattern[position]
        bound = integer_root(limit // core, exponent)
        for prime in primes[:bisect_right(primes, bound)]:
            if prime not in used:
                enumerate_cores(
                    pattern, position + 1, core * prime ** exponent, used + (prime,)
                )

    for pattern in EXPONENT_PATTERNS:
        enumerate_cores(pattern, 0, 1, ())
    return answer


if __name__ == "__main__":
    print(lattice_point_integer_sum(10 ** 11))
