"""
Project Euler Problem 193: Squarefree Numbers
https://projecteuler.net/problem=193

Count squarefree positive integers below 2^50.

Answer: 684465067343069
"""
from array import array
from math import isqrt

import numpy as np


def mobius_values(limit: int) -> array:
    """Compute mu(1..limit) with a linear sieve."""
    values = array("b", [0]) * (limit + 1)
    composite = bytearray(limit + 1)
    primes = array("I")
    values[1] = 1
    for number in range(2, limit + 1):
        if not composite[number]:
            primes.append(number)
            values[number] = -1
        for prime in primes:
            product = number * prime
            if product > limit:
                break
            composite[product] = 1
            if number % prime == 0:
                values[product] = 0
                break
            values[product] = -values[number]
    return values


def squarefree_count(exclusive_limit: int) -> int:
    maximum = exclusive_limit - 1
    root = isqrt(maximum)
    mobius = np.frombuffer(mobius_values(root), dtype=np.int8)
    total = 0
    chunk_size = 1_000_000
    for start in range(1, root + 1, chunk_size):
        end = min(root + 1, start + chunk_size)
        divisors = np.arange(start, end, dtype=np.int64)
        total += int(np.sum(
            mobius[start:end] * (maximum // (divisors * divisors)),
            dtype=np.int64,
        ))
    return total


if __name__ == "__main__":
    print(squarefree_count(2 ** 50))
