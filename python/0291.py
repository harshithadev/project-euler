"""
Project Euler Problem 291: Panaitopol Primes
https://projecteuler.net/problem=291

Count Panaitopol primes below 5*10^15.

Answer: 4037526
"""
from math import isqrt

import numpy as np
from numba import njit


def _maximum_index(limit: int) -> int:
    index = (isqrt(2 * limit - 1) - 1) // 2
    while 2 * index * index + 2 * index + 1 >= limit:
        index -= 1
    while 2 * (index + 1) ** 2 + 2 * (index + 1) + 1 < limit:
        index += 1
    return index


@njit
def _polynomial_prime_count(last: int) -> int:
    # A residual sieve for Q(n)=2n^2+2n+1.  If p divides Q(i), then it also
    # divides Q(n) at n=i and n=-i-1 modulo p.
    residuals = np.empty(last + 1, dtype=np.int64)
    residuals[0] = 1
    for index in range(1, last + 1):
        residuals[index] = 2 * index * index + 2 * index + 1

    count = 0
    for index in range(1, last + 1):
        original = 2 * index * index + 2 * index + 1
        if residuals[index] == original:
            count += 1

        prime = residuals[index]
        if prime <= 1 or prime > index + last + 1:
            continue

        start = index + prime
        for target in range(start, last + 1, prime):
            value = residuals[target]
            while value % prime == 0:
                value //= prime
            residuals[target] = value

        start = (-index - 1) % prime
        if start == 0:
            start = prime
        if start <= index:
            start += ((index - start) // prime + 1) * prime
        for target in range(start, last + 1, prime):
            value = residuals[target]
            while value % prime == 0:
                value //= prime
            residuals[target] = value
    return count


def panaitopol_prime_count(limit: int) -> int:
    # The defining quotient is prime exactly for values 2n^2+2n+1.
    return _polynomial_prime_count(_maximum_index(limit))


if __name__ == "__main__":
    print(panaitopol_prime_count(5_000_000_000_000_000))
