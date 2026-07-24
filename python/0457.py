"""
Project Euler Problem 457: A Polynomial Modulo the Square of a Prime
https://projecteuler.net/problem=457

Find SR(10^7).

Answer: 2647787126797397063
"""

import numpy as np
from numba import njit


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
def square_root_13(prime):
    if modular_power(13, (prime - 1) // 2, prime) != 1:
        return 0
    if prime % 4 == 3:
        return modular_power(13, (prime + 1) // 4, prime)
    odd_part = prime - 1
    shifts = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        shifts += 1
    nonresidue = 2
    while modular_power(
        nonresidue, (prime - 1) // 2, prime
    ) != prime - 1:
        nonresidue += 1
    root = modular_power(13, (odd_part + 1) // 2, prime)
    residue = modular_power(13, odd_part, prime)
    coefficient = modular_power(nonresidue, odd_part, prime)
    exponent = shifts
    while residue != 1:
        index = 1
        square = residue * residue % prime
        while square != 1:
            square = square * square % prime
            index += 1
        adjustment = modular_power(
            coefficient, 1 << (exponent - index - 1), prime
        )
        root = root * adjustment % prime
        coefficient = adjustment * adjustment % prime
        residue = residue * coefficient % prime
        exponent = index
    return root


@njit(cache=True)
def polynomial_root_sum(limit):
    flags = np.ones(limit // 2 + 1, dtype=np.uint8)
    flags[0] = 0
    for prime in range(3, int(limit ** 0.5) + 1, 2):
        if flags[prime // 2]:
            for multiple in range(
                prime * prime, limit + 1, 2 * prime
            ):
                flags[multiple // 2] = 0
    result = 0
    for prime in range(3, limit + 1, 2):
        if not flags[prime // 2]:
            continue
        root = square_root_13(prime)
        if root == 0:
            continue
        if prime == 3:
            result += 5
            continue
        inverse_derivative = modular_power(
            2 * root % prime, prime - 2, prime
        )
        correction = (
            -(root * root - 13) // prime
            * inverse_derivative
        ) % prime
        lifted = root + correction * prime
        square_modulus = prime * prime
        if lifted & 1:
            candidate = (lifted + 3) // 2
        else:
            candidate = (square_modulus - lifted + 3) // 2
        result += candidate
    return result


if __name__ == "__main__":
    print(polynomial_root_sum(10**7))
