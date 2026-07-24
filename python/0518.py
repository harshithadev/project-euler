"""
Project Euler Problem 518: Prime Triples and Geometric Sequences
https://projecteuler.net/problem=518

Find S(10^8).

Answer: 100315739184392
"""

import numpy as np
from numba import njit


@njit(cache=True)
def prime_flags(limit):
    flags = np.ones(limit, dtype=np.uint8)
    flags[0] = flags[1] = 0
    for prime in range(2, int(limit**0.5) + 1):
        if flags[prime]:
            for multiple in range(prime * prime, limit, prime):
                flags[multiple] = 0
    return flags


@njit(cache=True)
def triple_sum(limit):
    flags = prime_flags(limit)
    total = 0
    x = 2
    while x * x < limit:
        multiplier = 1
        while multiplier * x * x < limit:
            first = multiplier * x * x - 1
            if flags[first]:
                step = 1 if x & 1 else 2
                y = 1
                while y < x:
                    second = multiplier * x * y - 1
                    third = multiplier * y * y - 1
                    if flags[second] and flags[third]:
                        a, b = x, y
                        while b:
                            a, b = b, a % b
                        if a == 1:
                            total += first + second + third
                    y += step
            multiplier += 1
        x += 1
    return total


if __name__ == "__main__":
    assert triple_sum(100) == 1035
    print(triple_sum(100_000_000))
