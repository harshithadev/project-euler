"""
Project Euler Problem 223: Almost Right-angled Triangles I
https://projecteuler.net/problem=223

Count barely acute triangles with perimeter at most 25,000,000.

Answer: 61614848
"""
from math import sqrt

import numpy as np
from numba import njit


@njit
def barely_acute_count(perimeter_limit: int) -> int:
    maximum_a = perimeter_limit // 3
    smallest_factor = np.zeros(maximum_a + 2, dtype=np.int32)
    for prime in range(2, int(sqrt(maximum_a + 1)) + 1):
        if smallest_factor[prime] == 0:
            for multiple in range(prime * prime, maximum_a + 2, prime):
                if smallest_factor[multiple] == 0:
                    smallest_factor[multiple] = prime

    primes = np.empty(32, dtype=np.int64)
    exponents = np.empty(32, dtype=np.int64)
    divisors = np.empty(8192, dtype=np.int64)

    # The a=1 family is (1,b,b).
    total = (perimeter_limit - 1) // 2
    for a in range(2, maximum_a + 1):
        prime_count = 0
        for adjacent in (a - 1, a + 1):
            residual = adjacent
            while residual > 1:
                prime = int(smallest_factor[residual])
                if prime == 0:
                    prime = residual
                exponent = 0
                while residual % prime == 0:
                    residual //= prime
                    exponent += 1

                found = -1
                for index in range(prime_count):
                    if primes[index] == prime:
                        found = index
                        break
                if found >= 0:
                    exponents[found] += exponent
                else:
                    primes[prime_count] = prime
                    exponents[prime_count] = exponent
                    prime_count += 1

        divisor_count = 1
        divisors[0] = 1
        for index in range(prime_count):
            old_count = divisor_count
            power = 1
            for _ in range(exponents[index]):
                power *= primes[index]
                for old_index in range(old_count):
                    divisors[divisor_count] = divisors[old_index] * power
                    divisor_count += 1

        product = a * a - 1
        for index in range(divisor_count):
            difference = divisors[index]  # c-b
            if difference * difference > product:
                continue
            sum_bc = product // difference
            if (
                (difference ^ sum_bc) & 1 == 0
                and sum_bc - difference >= 2 * a
                and a + sum_bc <= perimeter_limit
            ):
                total += 1

    return total


if __name__ == "__main__":
    print(barely_acute_count(25_000_000))
