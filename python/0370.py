"""
Project Euler Problem 370: Geometric Triangles
https://projecteuler.net/problem=370

Count geometric triangles with perimeter at most 2.5*10^13.

Answer: 41791929448408
"""

import numpy as np
from numba import njit


@njit
def integer_square_root(number: int) -> int:
    root = int(number ** 0.5)
    while (root + 1) * (root + 1) <= number:
        root += 1
    while root * root > number:
        root -= 1
    return root


@njit
def greatest_common_divisor(first: int, second: int) -> int:
    while second:
        first, second = second, first % second
    return first


@njit
def geometric_triangle_count(perimeter_limit: int) -> int:
    maximum_n = integer_square_root(perimeter_limit // 3)
    smallest_factor = np.zeros(maximum_n + 1, dtype=np.int32)
    for prime in range(2, maximum_n + 1):
        if smallest_factor[prime] != 0:
            continue
        smallest_factor[prime] = prime
        if prime * prime <= maximum_n:
            for multiple in range(
                    prime * prime, maximum_n + 1, prime):
                if smallest_factor[multiple] == 0:
                    smallest_factor[multiple] = prime

    threshold = max(
        200, int((perimeter_limit / 16.0) ** (1.0 / 3.0))
    )
    total = 0
    distinct_factors = np.empty(16, dtype=np.int32)
    for n in range(1, maximum_n + 1):
        n_squared = n * n
        ratio_maximum = (
            n + integer_square_root(5 * n_squared)
        ) // 2
        discriminant = 4 * perimeter_limit - 3 * n_squared
        perimeter_maximum = (
            integer_square_root(discriminant) - n
        ) // 2
        maximum_m = min(ratio_maximum, perimeter_maximum)
        if maximum_m < n:
            continue

        if n <= threshold:
            for m in range(n, maximum_m + 1):
                if greatest_common_divisor(m, n) == 1:
                    total += perimeter_limit // (
                        m * m + m * n + n_squared
                    )
            continue

        factor_count = 0
        remaining = n
        while remaining > 1:
            prime = int(smallest_factor[remaining])
            distinct_factors[factor_count] = prime
            factor_count += 1
            while remaining % prime == 0:
                remaining //= prime

        m = n
        while m <= maximum_m:
            form = m * m + m * n + n_squared
            quotient = perimeter_limit // form
            form_limit = perimeter_limit // quotient
            end = (
                integer_square_root(
                    4 * form_limit - 3 * n_squared
                ) - n
            ) // 2
            end = min(end, maximum_m)

            coprime_count = 0
            for mask in range(1 << factor_count):
                divisor = 1
                parity = 0
                for index in range(factor_count):
                    if mask & (1 << index):
                        divisor *= distinct_factors[index]
                        parity ^= 1
                multiples = (
                    end // divisor - (m - 1) // divisor
                )
                coprime_count += (
                    -multiples if parity else multiples
                )
            total += quotient * coprime_count
            m = end + 1
    return total


if __name__ == "__main__":
    print(geometric_triangle_count(25_000_000_000_000))
