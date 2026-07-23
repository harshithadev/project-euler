"""
Project Euler Problem 231: Prime Factorisation of Binomial Coefficients
https://projecteuler.net/problem=231

Sum the prime factors of C(20,000,000, 15,000,000), with multiplicity.

Answer: 7526965179680
"""
from math import isqrt

import numpy as np


def primes_up_to(limit: int) -> np.ndarray:
    sieve = np.ones(limit + 1, dtype=np.bool_)
    sieve[:2] = False
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            sieve[prime * prime::prime] = False
    return np.flatnonzero(sieve)


def factorial_prime_exponent(factorial: int, prime: int) -> int:
    exponent = 0
    power = prime
    while power <= factorial:
        exponent += factorial // power
        power *= prime
    return exponent


def binomial_prime_factor_sum(total: int, selected: int) -> int:
    other = total - selected
    answer = 0
    for prime_value in primes_up_to(total):
        prime = int(prime_value)
        exponent = (
            factorial_prime_exponent(total, prime)
            - factorial_prime_exponent(selected, prime)
            - factorial_prime_exponent(other, prime)
        )
        answer += prime * exponent
    return answer


if __name__ == "__main__":
    print(binomial_prime_factor_sum(20_000_000, 15_000_000))
