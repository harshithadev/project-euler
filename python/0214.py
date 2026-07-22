"""
Project Euler Problem 214: Totient Chains
https://projecteuler.net/problem=214

Sum primes below 40,000,000 whose totient chains have length 25.

Answer: 1677366278943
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


def totient_chain_prime_sum(
    limit: int, target_length: int, block_size: int = 2_000_000
) -> int:
    primes = primes_up_to(isqrt(limit - 1))
    chain_lengths = np.zeros(limit, dtype=np.uint8)
    chain_lengths[1] = 1
    total = 0

    for low in range(2, limit, block_size):
        high = min(limit, low + block_size)
        numbers = np.arange(low, high, dtype=np.uint32)
        remaining = numbers.copy()
        totients = numbers.copy()

        for prime_value in primes:
            prime = int(prime_value)
            if prime * prime >= high:
                break
            offset = (-low) % prime
            residuals = remaining[offset::prime]
            phi_values = totients[offset::prime]
            phi_values -= phi_values // prime
            divisible = residuals % prime == 0
            while divisible.any():
                residuals[divisible] //= prime
                divisible = residuals % prime == 0

        has_large_prime = remaining > 1
        totients[has_large_prime] -= (
            totients[has_large_prime] // remaining[has_large_prime]
        )
        is_prime = totients == numbers - 1

        current = numbers.copy()
        steps = np.zeros(high - low, dtype=np.uint8)
        active = current >= low
        while active.any():
            current[active] = totients[(current[active] - low).astype(np.int64)]
            steps[active] += 1
            active = current >= low

        lengths = steps + chain_lengths[current.astype(np.int64)]
        chain_lengths[low:high] = lengths
        total += int(numbers[is_prime & (lengths == target_length)].sum(dtype=np.uint64))

    return total


if __name__ == "__main__":
    print(totient_chain_prime_sum(40_000_000, 25))
