"""
Project Euler Problem 211: Divisor Square Sum
https://projecteuler.net/problem=211

Sum n < 64,000,000 for which sigma_2(n) is a perfect square.

Answer: 1922364685
"""
from math import isqrt

import numpy as np


def primes_up_to(limit: int) -> np.ndarray:
    sieve = np.ones(limit + 1, dtype=np.bool_)
    sieve[:2] = False
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            sieve[prime * prime::prime] = False
    return np.flatnonzero(sieve)


def divisor_square_sum_total(limit: int, block_size: int = 4_000_000) -> int:
    """Factor consecutive blocks and evaluate sigma_2 multiplicatively."""
    primes = primes_up_to(isqrt(limit - 1))
    total = 0

    for low in range(1, limit, block_size):
        high = min(limit, low + block_size)
        remaining = np.arange(low, high, dtype=np.uint64)
        sigma = np.ones(high - low, dtype=np.uint64)

        for prime_value in primes:
            prime = int(prime_value)
            if prime * prime >= high:
                break
            offset = (-low) % prime
            residuals = remaining[offset::prime]
            factor = np.ones(residuals.size, dtype=np.uint64)
            prime_square = prime * prime
            power = prime_square
            divisible = residuals % prime == 0
            while divisible.any():
                residuals[divisible] //= prime
                factor[divisible] += power
                power *= prime_square
                divisible = residuals % prime == 0
            sigma[offset::prime] *= factor

        has_large_prime = remaining > 1
        sigma[has_large_prime] *= (
            1 + remaining[has_large_prime] * remaining[has_large_prime]
        )

        roots = np.sqrt(sigma).astype(np.uint64)
        roots += (roots + 1) * (roots + 1) <= sigma
        roots -= roots * roots > sigma
        square = roots * roots == sigma
        numbers = np.arange(low, high, dtype=np.uint64)
        total += int(numbers[square].sum())

    return total


if __name__ == "__main__":
    print(divisor_square_sum_total(64_000_000))
