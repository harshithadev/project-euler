"""
Project Euler Problem 283: Integer Sided Triangles with Integral Ratio
https://projecteuler.net/problem=283

Sum perimeters of triangles whose area/perimeter is an integer at most 1000.

Answer: 28038042525570324
"""
from math import isqrt

import numpy as np
from numba import njit


@njit
def _smallest_prime_factors(limit: int):
    spf = np.zeros(limit + 1, dtype=np.int32)
    spf[1] = 1
    for value in range(2, limit + 1, 2):
        spf[value] = 2
    value = 3
    while value <= limit:
        if spf[value] == 0:
            spf[value] = value
            if value * value <= limit:
                for multiple in range(value * value, limit + 1, 2 * value):
                    if spf[multiple] == 0:
                        spf[multiple] = value
        value += 2
    return spf


@njit
def _add_factorization(value, spf, primes, exponents, count):
    while value > 1:
        prime = spf[value]
        exponent = 0
        while value % prime == 0:
            value //= prime
            exponent += 1
        location = -1
        for index in range(count):
            if primes[index] == prime:
                location = index
                break
        if location < 0:
            primes[count] = prime
            exponents[count] = exponent
            count += 1
        else:
            exponents[location] += exponent
    return count


@njit
def _perimeter_sum(maximum_ratio: int) -> int:
    maximum_radius = 2 * maximum_ratio
    maximum_n = maximum_radius * maximum_radius
    maximum_x = int((3 * maximum_n) ** 0.5) + 1
    spf = _smallest_prime_factors(maximum_n + maximum_x * maximum_x)

    primes = np.empty(32, dtype=np.int64)
    exponents = np.empty(32, dtype=np.int64)
    divisors = np.empty(262144, dtype=np.int64)
    total = 0

    for radius in range(2, maximum_radius + 1, 2):
        n = radius * radius
        x_bound = int((3 * n) ** 0.5)
        while (x_bound + 1) * (x_bound + 1) <= 3 * n:
            x_bound += 1
        while x_bound * x_bound > 3 * n:
            x_bound -= 1

        for x in range(1, x_bound + 1):
            factor_count = 0
            factor_count = _add_factorization(
                n, spf, primes, exponents, factor_count,
            )
            factor_count = _add_factorization(
                x * x + n, spf, primes, exponents, factor_count,
            )

            divisor_count = 1
            divisors[0] = 1
            divisor_limit = 2 * n
            for factor_index in range(factor_count):
                old_count = divisor_count
                multiplier = 1
                for _ in range(exponents[factor_index]):
                    multiplier *= primes[factor_index]
                    for divisor_index in range(old_count):
                        new_divisor = divisors[divisor_index] * multiplier
                        if new_divisor <= divisor_limit:
                            divisors[divisor_count] = new_divisor
                            divisor_count += 1

            for divisor_index in range(divisor_count):
                d = divisors[divisor_index]
                if (n + d) % x:
                    continue
                y = (n + d) // x
                if y < x or n * (x + y) % d:
                    continue
                z = n * (x + y) // d
                if z >= y:
                    total += 2 * (x + y + z)
    return total


def integral_ratio_perimeter_sum(maximum_ratio: int) -> int:
    # With x=(a+b-c)/2 and cyclic y,z, Heron's identity becomes
    # r^2(x+y+z)=xyz.  For each even inradius r, putting d=xy-r^2 shows
    # d divides r^2(x^2+r^2), reducing the search to its divisors.
    return _perimeter_sum(maximum_ratio)


if __name__ == "__main__":
    print(integral_ratio_perimeter_sum(1000))
