"""
Project Euler Problem 465: Polar Polygons
https://projecteuler.net/problem=465

Find P(7^13) modulo 1000000007.

Answer: 585965659
"""

from functools import lru_cache

import numpy as np
from numba import njit


MODULUS = 1_000_000_007


@njit(cache=True)
def totient_prefix(limit):
    values = np.arange(limit + 1, dtype=np.int64)
    for prime in range(2, limit + 1):
        if values[prime] == prime:
            for multiple in range(prime, limit + 1, prime):
                values[multiple] -= values[multiple] // prime
    values[0] = 0
    for number in range(2, limit + 1):
        values[number] += values[number - 1]
    return values


def totient_sum_function(maximum, sieve_limit=5_000_000):
    prefix = totient_prefix(min(maximum, sieve_limit))

    @lru_cache(maxsize=None)
    def totient_sum(number):
        if number < len(prefix):
            return int(prefix[number])
        result = number * (number + 1) // 2
        left = 2
        while left <= number:
            quotient = number // left
            right = number // quotient
            result -= (right - left + 1) * totient_sum(quotient)
            left = right + 1
        return result

    return totient_sum


def polar_polygons(number, totient_sum=None):
    if totient_sum is None:
        totient_sum = totient_sum_function(number)
    product = 1
    first_sum = second_sum = 0
    previous_phi_sum = 0
    left = 1
    while left <= number:
        quotient = number // left
        right = number // quotient
        current_phi_sum = totient_sum(right)
        phi_sum = current_phi_sum - previous_phi_sum
        previous_phi_sum = current_phi_sum
        exponent = 4 * phi_sum

        product *= pow(quotient + 1, exponent % (MODULUS - 1), MODULUS)
        product %= MODULUS
        first_sum += exponent * quotient
        second_sum += exponent * quotient * quotient
        first_sum %= MODULUS
        second_sum %= MODULUS
        left = right + 1
    return (
        product * product - 2 * product * first_sum + second_sum - 1
    ) % MODULUS


def polar_polygons_exact(number):
    phi = list(range(number + 1))
    for prime in range(2, number + 1):
        if phi[prime] == prime:
            for multiple in range(prime, number + 1, prime):
                phi[multiple] -= phi[multiple] // prime
    product = 1
    first_sum = second_sum = 0
    for divisor in range(1, number + 1):
        quotient = number // divisor
        count = 4 * phi[divisor]
        product *= (quotient + 1) ** count
        first_sum += count * quotient
        second_sum += count * quotient * quotient
    return product * product - 2 * product * first_sum + second_sum - 1


if __name__ == "__main__":
    assert polar_polygons_exact(1) == 131
    assert polar_polygons_exact(2) == 1648531
    assert polar_polygons_exact(3) == 1099461296175
    target = 7**13
    summatory_phi = totient_sum_function(target)
    assert polar_polygons(343, summatory_phi) == 937293740
    print(polar_polygons(target, summatory_phi))
