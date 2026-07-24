"""
Project Euler Problem 439: Sum of Sum of Divisors
https://projecteuler.net/problem=439

Find S(10^11) modulo 10^9.

Answer: 968697378
"""

import numpy as np
from numba import njit


MODULUS = 10**9


@njit
def triangular_mod(value):
    if value & 1:
        return (
            value % MODULUS
            * ((value + 1) // 2 % MODULUS)
        ) % MODULUS
    return (
        value // 2 % MODULUS
        * ((value + 1) % MODULUS)
    ) % MODULUS


@njit
def interval_sum_mod(start, end):
    return (
        triangular_mod(end) - triangular_mod(start - 1)
    ) % MODULUS


@njit
def summatory_sigma(value, small, small_limit):
    if value <= small_limit:
        return small[value]
    result = 0
    start = 1
    while start <= value:
        quotient = value // start
        end = value // quotient
        result = (
            result
            + quotient % MODULUS
            * interval_sum_mod(start, end)
        ) % MODULUS
        start = end + 1
    return result


@njit(cache=True)
def divisor_product_sum(limit: int) -> int:
    sieve_limit = min(
        3_000_000, max(int(limit ** (2 / 3)), int(limit ** 0.5))
    )
    mobius = np.zeros(sieve_limit + 1, dtype=np.int8)
    composite = np.zeros(sieve_limit + 1, dtype=np.uint8)
    primes = np.empty(sieve_limit // 2 + 1, dtype=np.int32)
    prime_count = 0
    mobius[1] = 1
    for number in range(2, sieve_limit + 1):
        if not composite[number]:
            primes[prime_count] = number
            prime_count += 1
            mobius[number] = -1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > sieve_limit:
                break
            composite[product] = 1
            if number % prime == 0:
                mobius[product] = 0
                break
            mobius[product] = -mobius[number]

    prefix = np.zeros(sieve_limit + 1, dtype=np.int64)
    for number in range(1, sieve_limit + 1):
        prefix[number] = (
            prefix[number - 1] + number * mobius[number]
        ) % MODULUS

    large_count = limit // (sieve_limit + 1)
    large = np.zeros(large_count + 1, dtype=np.int64)
    for key in range(large_count, 0, -1):
        value = limit // key
        result = 1
        start = 2
        while start <= value:
            quotient = value // start
            end = value // quotient
            subtotal = (
                prefix[quotient]
                if quotient <= sieve_limit
                else large[limit // quotient]
            )
            result = (
                result
                - interval_sum_mod(start, end) * subtotal
            ) % MODULUS
            start = end + 1
        large[key] = result

    root = int(limit ** 0.5)
    sigma = np.zeros(root + 1, dtype=np.int64)
    for divisor in range(1, root + 1):
        for multiple in range(divisor, root + 1, divisor):
            sigma[multiple] += divisor
    sigma_prefix = np.zeros(root + 1, dtype=np.int64)
    for number in range(1, root + 1):
        sigma_prefix[number] = (
            sigma_prefix[number - 1] + sigma[number]
        ) % MODULUS

    answer = 0
    previous = 0
    start = 1
    while start <= limit:
        quotient = limit // start
        end = limit // quotient
        current = (
            prefix[end]
            if end <= sieve_limit
            else large[limit // end]
        )
        segment = (current - previous) % MODULUS
        previous = current
        sigma_sum = summatory_sigma(
            quotient, sigma_prefix, root
        )
        answer = (
            answer + segment * sigma_sum % MODULUS * sigma_sum
        ) % MODULUS
        start = end + 1
    return answer


def brute_force(limit: int) -> int:
    sigma = [0] * (limit * limit + 1)
    for divisor in range(1, len(sigma)):
        for multiple in range(divisor, len(sigma), divisor):
            sigma[multiple] += divisor
    return sum(
        sigma[first * second]
        for first in range(1, limit + 1)
        for second in range(1, limit + 1)
    )


if __name__ == "__main__":
    assert brute_force(3) == 59
    assert divisor_product_sum(100_000) == 215766508
    print(divisor_product_sum(10**11))
