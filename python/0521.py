"""
Project Euler Problem 521: Smallest Prime Factor
https://projecteuler.net/problem=521

Find S(10^12) modulo 10^9.

Answer: 44389811
"""

from math import isqrt

import numpy as np
from numba import njit


MODULUS = 10**9


@njit(cache=True)
def smallest_prime_factor_sum(limit):
    root = int(limit**0.5)
    while (root + 1) * (root + 1) <= limit:
        root += 1
    while root * root > limit:
        root -= 1
    small_count = np.zeros(root + 1, dtype=np.int64)
    small_sum = np.zeros(root + 1, dtype=np.int64)
    large_count = np.zeros(root + 1, dtype=np.int64)
    large_sum = np.zeros(root + 1, dtype=np.int64)
    for value in range(1, root + 1):
        small_count[value] = value - 1
        if value & 1:
            triangle = value % MODULUS * ((value + 1) // 2 % MODULUS)
        else:
            triangle = value // 2 % MODULUS * ((value + 1) % MODULUS)
        small_sum[value] = (triangle - 1) % MODULUS
        quotient = limit // value
        large_count[value] = quotient - 1
        if quotient & 1:
            triangle = quotient % MODULUS * (
                (quotient + 1) // 2 % MODULUS
            )
        else:
            triangle = quotient // 2 % MODULUS * (
                (quotient + 1) % MODULUS
            )
        large_sum[value] = (triangle - 1) % MODULUS
    result = 0
    for prime in range(2, root + 1):
        before_count = small_count[prime - 1]
        if small_count[prime] == before_count:
            continue
        before_sum = small_sum[prime - 1]
        result += prime * (large_count[prime] - before_count)
        result %= MODULUS
        for divisor in range(
            1, min(root, limit // (prime * prime)) + 1
        ):
            quotient = limit // (divisor * prime)
            if quotient <= root:
                count, total = (
                    small_count[quotient],
                    small_sum[quotient],
                )
            else:
                index = limit // quotient
                count, total = large_count[index], large_sum[index]
            large_count[divisor] -= count - before_count
            large_sum[divisor] -= prime * (total - before_sum)
            large_sum[divisor] %= MODULUS
        for value in range(root, prime * prime - 1, -1):
            quotient = value // prime
            small_count[value] -= small_count[quotient] - before_count
            small_sum[value] -= prime * (
                small_sum[quotient] - before_sum
            )
            small_sum[value] %= MODULUS
    return (result + large_sum[1]) % MODULUS


if __name__ == "__main__":
    assert smallest_prime_factor_sum(100) == 1257
    print(smallest_prime_factor_sum(10**12))
