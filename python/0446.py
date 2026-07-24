"""
Project Euler Problem 446: Retractions B
https://projecteuler.net/problem=446

Find sum(R(n^4+4), n=1..10^7) modulo 1,000,000,007.

Answer: 907803852
"""

import numpy as np
from numba import njit


MODULUS = 1_000_000_007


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
def square_root_minus_one(prime):
    candidate = 2
    while modular_power(
        candidate, (prime - 1) // 2, prime
    ) != prime - 1:
        candidate += 1
    return modular_power(candidate, (prime - 1) // 4, prime)


@njit(cache=True)
def polynomial_retraction_sum(limit: int) -> int:
    maximum = limit + 1
    prime_flags = np.ones(maximum // 2 + 1, dtype=np.uint8)
    prime_flags[0] = 0
    for prime in range(3, int(maximum ** 0.5) + 1, 2):
        if prime_flags[prime // 2]:
            for multiple in range(
                prime * prime, maximum + 1, 2 * prime
            ):
                prime_flags[multiple // 2] = 0

    remaining = np.empty(maximum + 1, dtype=np.int64)
    product = np.ones(maximum + 1, dtype=np.int64)
    for value in range(maximum + 1):
        remaining[value] = value * value + 1
    for value in range(1, maximum + 1, 2):
        remaining[value] //= 2
        product[value] = 3

    for prime in range(5, maximum + 1, 4):
        if not prime_flags[prime // 2]:
            continue
        root = square_root_minus_one(prime)
        for residue in (root, prime - root):
            for value in range(residue, maximum + 1, prime):
                power = prime
                remaining[value] //= prime
                while remaining[value] % prime == 0:
                    remaining[value] //= prime
                    power *= prime
                product[value] = (
                    product[value]
                    * ((power + 1) % MODULUS)
                    % MODULUS
                )
    for value in range(maximum + 1):
        if remaining[value] > 1:
            product[value] = (
                product[value]
                * ((remaining[value] + 1) % MODULUS)
                % MODULUS
            )

    correction = (
        5 * modular_power(9, MODULUS - 2, MODULUS)
        % MODULUS
    )
    answer = 0
    for number in range(1, limit + 1):
        unitary_sum = (
            product[number - 1] * product[number + 1]
            % MODULUS
        )
        if number % 2 == 0:
            unitary_sum = unitary_sum * correction % MODULUS
        left = ((number - 1) ** 2 + 1) % MODULUS
        right = ((number + 1) ** 2 + 1) % MODULUS
        answer = (
            answer + unitary_sum - left * right
        ) % MODULUS
    return answer


if __name__ == "__main__":
    assert polynomial_retraction_sum(1024) == (
        77532377300600 % MODULUS
    )
    print(polynomial_retraction_sum(10_000_000))
