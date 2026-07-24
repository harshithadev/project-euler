"""
Project Euler Problem 381: (prime-k) Factorial
https://projecteuler.net/problem=381

Sum S(p) for 5 <= p < 10^8.

Answer: 139602943319822
"""

import numpy as np
from numba import njit


def prime_factorial_value(prime: int) -> int:
    multiplier = 3 * (prime % 8) % 8
    return (multiplier * prime - 3) // 8


@njit(cache=True)
def prime_factorial_sum(limit: int) -> int:
    prime = np.ones(limit, dtype=np.uint8)
    prime[0] = prime[1] = 0
    root = int((limit - 1) ** 0.5)
    for value in range(2, root + 1):
        if prime[value]:
            for multiple in range(
                    value * value, limit, value):
                prime[multiple] = 0

    total = 0
    for value in range(5, limit):
        if prime[value]:
            multiplier = 3 * (value % 8) % 8
            total += (multiplier * value - 3) // 8
    return total


if __name__ == "__main__":
    print(prime_factorial_sum(100_000_000))
