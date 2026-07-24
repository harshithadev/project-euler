"""
Project Euler Problem 216: The Primality of 2n^2 - 1
https://projecteuler.net/problem=216

Count prime values of 2n^2-1 for 1 < n <= 50,000,000.

Answer: 5437849
"""
import numpy as np
from numba import njit


@njit
def prime_quadratic_count(limit: int) -> int:
    """Use the two modular roots of each discovered factor as sieve strides."""
    if limit < 2:
        return 0

    residuals = np.empty(limit + 1, dtype=np.int64)
    residuals[0] = residuals[1] = 1
    for index in range(2, limit + 1):
        residuals[index] = 2 * index * index - 1

    prime_count = 0
    for index in range(2, limit + 1):
        original = 2 * index * index - 1
        if residuals[index] == original:
            prime_count += 1

        prime = residuals[index]
        if prime <= 1 or prime > index + limit:
            continue

        for target in range(index + prime, limit + 1, prime):
            value = residuals[target]
            while value % prime == 0:
                value //= prime
            residuals[target] = value

        start = (-index) % prime
        if start <= index:
            start += ((index - start) // prime + 1) * prime
        for target in range(start, limit + 1, prime):
            value = residuals[target]
            while value % prime == 0:
                value //= prime
            residuals[target] = value

    return prime_count


if __name__ == "__main__":
    print(prime_quadratic_count(50_000_000))
