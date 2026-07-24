"""
Project Euler Problem 429: Sum of Squares of Unitary Divisors
https://projecteuler.net/problem=429

Find S(100,000,000!) modulo 1,000,000,009.

Answer: 98792821
"""

import numpy as np
from numba import njit


MODULUS = 1_000_000_009


@njit
def modular_power(base: int, exponent: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % MODULUS
        base = base * base % MODULUS
        exponent //= 2
    return result


@njit(cache=True)
def unitary_square_sum(limit: int) -> int:
    """
    If p^e exactly divides n!, its unitary divisors choose either 1 or p^e.
    Hence S(n!) is the product of (1 + p^(2e)) over primes p <= n.
    """
    odd_primes = np.ones(limit // 2 + 1, dtype=np.uint8)
    odd_primes[0] = 0
    for prime in range(3, int(limit ** 0.5) + 1, 2):
        if odd_primes[prime // 2]:
            for multiple in range(
                prime * prime, limit + 1, 2 * prime
            ):
                odd_primes[multiple // 2] = 0

    answer = 1
    exponent = 0
    power = 2
    while power <= limit:
        exponent += limit // power
        power *= 2
    answer = (
        answer * (1 + modular_power(2, 2 * exponent))
    ) % MODULUS

    for prime in range(3, limit + 1, 2):
        if not odd_primes[prime // 2]:
            continue
        exponent = 0
        power = prime
        while power <= limit:
            exponent += limit // power
            if power > limit // prime:
                break
            power *= prime
        answer = (
            answer
            * (1 + modular_power(prime, 2 * exponent))
            % MODULUS
        )
    return answer


if __name__ == "__main__":
    assert unitary_square_sum(4) == 650
    print(unitary_square_sum(100_000_000))
