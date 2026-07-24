"""
Project Euler Problem 448: Average Least Common Multiple
https://projecteuler.net/problem=448

Find S(99,999,999,019) modulo 999,999,017.

Answer: 106467648
"""

import numpy as np
from numba import njit


MODULUS = 999_999_017
INVERSE_TWO = pow(2, MODULUS - 2, MODULUS)
INVERSE_SIX = pow(6, MODULUS - 2, MODULUS)


@njit
def triangular_mod(number):
    return (
        number % MODULUS
        * ((number + 1) % MODULUS)
        % MODULUS
        * INVERSE_TWO
        % MODULUS
    )


@njit
def square_sum_mod(number):
    return (
        number % MODULUS
        * ((number + 1) % MODULUS)
        % MODULUS
        * ((2 * number + 1) % MODULUS)
        % MODULUS
        * INVERSE_SIX
        % MODULUS
    )


@njit(cache=True)
def average_lcm_sum(limit: int) -> int:
    sieve_limit = min(3_000_000, max(
        int(limit ** (2 / 3)), int(limit ** 0.5)
    ))
    totient = np.zeros(sieve_limit + 1, dtype=np.int64)
    composite = np.zeros(sieve_limit + 1, dtype=np.uint8)
    primes = np.empty(sieve_limit // 2 + 1, dtype=np.int32)
    prime_count = 0
    totient[1] = 1
    for number in range(2, sieve_limit + 1):
        if not composite[number]:
            primes[prime_count] = number
            prime_count += 1
            totient[number] = number - 1
        for index in range(prime_count):
            prime = primes[index]
            product = number * prime
            if product > sieve_limit:
                break
            composite[product] = 1
            if number % prime == 0:
                totient[product] = totient[number] * prime
                break
            totient[product] = totient[number] * (prime - 1)
    prefix = np.zeros(sieve_limit + 1, dtype=np.int64)
    for number in range(1, sieve_limit + 1):
        prefix[number] = (
            prefix[number - 1]
            + number * totient[number] % MODULUS
        ) % MODULUS

    large_count = limit // (sieve_limit + 1)
    large = np.zeros(large_count + 1, dtype=np.int64)
    for key in range(large_count, 0, -1):
        value = limit // key
        result = square_sum_mod(value)
        start = 2
        while start <= value:
            quotient = value // start
            end = value // quotient
            coefficient = (
                triangular_mod(end)
                - triangular_mod(start - 1)
            ) % MODULUS
            subtotal = (
                prefix[quotient]
                if quotient <= sieve_limit
                else large[limit // quotient]
            )
            result = (
                result - coefficient * subtotal
            ) % MODULUS
            start = end + 1
        large[key] = result

    answer = 0
    start = 1
    while start <= limit:
        quotient = limit // start
        end = limit // quotient
        f_value = (
            prefix[quotient]
            if quotient <= sieve_limit
            else large[limit // quotient]
        )
        prefix_j = (f_value + 1) * INVERSE_TWO % MODULUS
        answer = (
            answer
            + (end - start + 1) % MODULUS * prefix_j
        ) % MODULUS
        start = end + 1
    return answer


def brute_force(limit: int) -> int:
    from math import gcd

    return sum(
        sum(
            number * other // gcd(number, other)
            for other in range(1, number + 1)
        ) // number
        for number in range(1, limit + 1)
    )


if __name__ == "__main__":
    assert brute_force(100) == 122726
    assert average_lcm_sum(100) == 122726
    print(average_lcm_sum(99_999_999_019))
