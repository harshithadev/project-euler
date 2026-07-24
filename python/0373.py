"""
Project Euler Problem 373: Circumscribed Circles
https://projecteuler.net/problem=373

Sum integral circumradii not exceeding 10^7, with multiplicity.

Answer: 727227472448913
"""

import numpy as np
from numba import njit


@njit(cache=True)
def circumscribed_circle_sum(limit: int) -> int:
    smallest_factor = np.zeros(limit + 1, dtype=np.int32)
    for prime in range(2, limit + 1):
        if smallest_factor[prime] != 0:
            continue
        smallest_factor[prime] = prime
        if prime * prime <= limit:
            for multiple in range(
                    prime * prime, limit + 1, prime):
                if smallest_factor[multiple] == 0:
                    smallest_factor[multiple] = prime

    total = 0
    for radius in range(1, limit + 1):
        remaining = radius
        first_product = 1
        second_product = 1
        third_product = 1
        while remaining > 1:
            prime = int(smallest_factor[remaining])
            exponent = 0
            while remaining % prime == 0:
                remaining //= prime
                exponent += 1
            if prime % 4 == 1:
                first_product *= (
                    3 * exponent * exponent + 3 * exponent + 1
                )
                second_product *= 2 * exponent + 1
                third_product *= 2 * (exponent // 2) + 1
        if first_product > 1:
            triangle_count = (
                2 * first_product
                - 3 * second_product
                + 3 * third_product - 2
            ) // 6
            total += radius * triangle_count
    return total


if __name__ == "__main__":
    print(circumscribed_circle_sum(10_000_000))
