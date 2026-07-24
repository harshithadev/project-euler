"""
Project Euler Problem 412: Gnomon Numbering
https://projecteuler.net/problem=412

Find LC(10000,5000) modulo 76543217.

Answer: 38788800
"""

import numpy as np
from numba import njit


MODULUS = 76543217


@njit
def factorial_mod(number: int, modulus: int) -> int:
    result = 1
    for factor in range(2, number + 1):
        result = result * factor % modulus
    return result


@njit
def modular_power(base: int, exponent: int, modulus: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result


@njit(cache=True)
def numbering_count(outer: int, removed: int,
                    modulus: int = MODULUS) -> int:
    remainder = outer - removed
    maximum = 2 * outer - 1
    factorial = np.empty(maximum + 1, dtype=np.int64)
    inverse_factorial = np.empty(maximum + 1, dtype=np.int64)
    factorial[0] = 1
    for number in range(1, maximum + 1):
        factorial[number] = (
            factorial[number - 1] * number % modulus
        )
    inverse_factorial[maximum] = modular_power(
        factorial[maximum], modulus - 2, modulus
    )
    for number in range(maximum, 0, -1):
        inverse_factorial[number - 1] = (
            inverse_factorial[number] * number % modulus
        )
    result = factorial_mod(
        outer * outer - removed * removed, modulus
    )
    for number in range(1, removed):
        result = result * factorial[number] % modulus
    for number in range(1, remainder):
        result = result * factorial[number] % modulus
    for offset in range(remainder):
        result = result * factorial[
            2 * removed + offset
        ] % modulus
        result = result * inverse_factorial[
            removed + offset
        ] % modulus
    for number in range(remainder, outer):
        result = result * inverse_factorial[number] % modulus
    for number in range(outer + removed, 2 * outer):
        result = result * inverse_factorial[number] % modulus
    return result


if __name__ == "__main__":
    assert numbering_count(3, 0) == 42
    assert numbering_count(5, 3) == 250250
    assert numbering_count(6, 3) == 406029023400 % MODULUS
    assert numbering_count(10, 5) == 61251715
    print(numbering_count(10000, 5000))
