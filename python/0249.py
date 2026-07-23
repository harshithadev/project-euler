"""
Project Euler Problem 249: Prime Subset Sums
https://projecteuler.net/problem=249

Count subsets of the primes below 5000 whose sums are prime, modulo 10^16.

Answer: 9275262564250418
"""
from math import isqrt

import numpy as np


def prime_flags(limit: int) -> np.ndarray:
    flags = np.ones(limit, dtype=np.bool_)
    flags[:2] = False
    for prime in range(2, isqrt(limit - 1) + 1):
        if flags[prime]:
            flags[prime * prime::prime] = False
    return flags


def prime_subset_sum_count(prime_limit: int, modulus: int) -> int:
    prime_values = np.flatnonzero(prime_flags(prime_limit))
    maximum_sum = int(prime_values.sum())
    counts = np.zeros(maximum_sum + 1, dtype=np.int64)
    counts[0] = 1

    current_sum = 0
    for value in prime_values:
        prime = int(value)
        counts[prime:current_sum + prime + 1] = (
            counts[prime:current_sum + prime + 1] + counts[:current_sum + 1]
        ) % modulus
        current_sum += prime

    prime_sums = counts[prime_flags(maximum_sum + 1)]
    return sum(map(int, prime_sums)) % modulus


if __name__ == "__main__":
    print(prime_subset_sum_count(5000, 10 ** 16))
