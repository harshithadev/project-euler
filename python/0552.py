"""
Project Euler Problem 552: Chinese Leftovers II
https://projecteuler.net/problem=552

Find S(300000).

Answer: 326227335
"""

from math import isqrt

import numpy as np
from numba import njit


def primes_through(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [n for n in range(2, limit + 1) if flags[n]]


def chinese_remainder_value(k):
    primes = primes_through(1000)
    value, product = 0, 1
    for index, prime in enumerate(primes[:k], start=1):
        multiplier = (
            (index - value) * pow(product % prime, -1, prime)
        ) % prime
        value += multiplier * product
        product *= prime
    return value


@njit
def modular_power(base, exponent, modulus):
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result


@njit
def residue_search(primes):
    count = len(primes)
    values = np.empty(count, dtype=np.int64)
    products = np.empty(count, dtype=np.int64)
    found = np.zeros(count, dtype=np.uint8)
    for index in range(count):
        prime = primes[index]
        values[index] = 1 % prime
        products[index] = 2 % prime
    for index in range(1, count):
        prime = primes[index]
        multiplier = (
            (index + 1 - values[index])
            * modular_power(products[index], prime - 2, prime)
        ) % prime
        for later in range(index + 1, count):
            modulus = primes[later]
            values[later] = (
                values[later] + products[later] * multiplier
            ) % modulus
            products[later] = products[later] * prime % modulus
            if values[later] == 0:
                found[later] = 1
    result = 0
    for index in range(count):
        if found[index]:
            result += primes[index]
    return result


def chinese_leftover_sum(limit):
    return int(residue_search(np.array(primes_through(limit), dtype=np.int64)))


if __name__ == "__main__":
    assert chinese_remainder_value(2) == 5
    assert chinese_remainder_value(5) == 1523
    assert chinese_remainder_value(10) == 5765999453
    assert chinese_leftover_sum(50) == 69
    print(chinese_leftover_sum(300_000))
