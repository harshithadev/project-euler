"""
Project Euler Problem 454: Diophantine Reciprocals III
https://projecteuler.net/problem=454

Find F(10^12).

Answer: 5435004633092
"""

import numpy as np
from numba import njit


@njit
def floor_segment_sum(value, low, high):
    result = 0
    index = low + 1
    while index <= high:
        quotient = value // index
        if quotient == 0:
            break
        end = min(high, value // quotient)
        result += quotient * (end - index + 1)
        index = end + 1
    return result


@njit(cache=True)
def reciprocal_solutions(limit: int) -> int:
    root = int(limit ** 0.5)
    smallest = np.zeros(root + 1, dtype=np.int32)
    primes = np.empty(root // 2 + 1, dtype=np.int32)
    prime_count = 0
    for number in range(2, root + 1):
        if smallest[number] == 0:
            smallest[number] = number
            primes[prime_count] = number
            prime_count += 1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > root:
                break
            smallest[product] = prime
            if prime == smallest[number]:
                break

    factors = np.empty(16, dtype=np.int64)
    divisors = np.empty(256, dtype=np.int64)
    signs = np.empty(256, dtype=np.int8)
    total = 0
    for number in range(2, root + 1):
        remaining = number
        factor_count = 0
        while remaining > 1:
            prime = smallest[remaining]
            factors[factor_count] = prime
            factor_count += 1
            while remaining % prime == 0:
                remaining //= prime
        divisor_count = 1
        divisors[0] = 1
        signs[0] = 1
        for factor_index in range(factor_count):
            prime = factors[factor_index]
            old_count = divisor_count
            for index in range(old_count):
                divisors[divisor_count] = divisors[index] * prime
                signs[divisor_count] = -signs[index]
                divisor_count += 1
        quotient_limit = limit // number
        for index in range(divisor_count):
            divisor = divisors[index]
            reduced = number // divisor
            if reduced <= 1:
                continue
            value = quotient_limit // divisor
            total += (
                signs[index]
                * floor_segment_sum(
                    value, reduced, 2 * reduced - 1
                )
            )
    return total


if __name__ == "__main__":
    assert reciprocal_solutions(15) == 4
    assert reciprocal_solutions(1000) == 1069
    print(reciprocal_solutions(10**12))
