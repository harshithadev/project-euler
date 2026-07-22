"""
Project Euler Problem 188: Hyperexponentiation
https://projecteuler.net/problem=188

Find the last eight digits of 1777 tetrated to height 1855.

Answer: 95962097
"""
from functools import lru_cache
from math import isqrt


@lru_cache(maxsize=None)
def totient(number: int) -> int:
    result = number
    remaining = number
    factor = 2
    while factor <= isqrt(remaining):
        if remaining % factor == 0:
            result -= result // factor
            while remaining % factor == 0:
                remaining //= factor
        factor += 1
    if remaining > 1:
        result -= result // remaining
    return result


def tetration_mod(base: int, height: int, modulus: int) -> int:
    """Descend the Euler-totient chain; the problem's base is coprime to it."""
    if modulus == 1:
        return 0
    if height == 1:
        return base % modulus
    exponent = tetration_mod(base, height - 1, totient(modulus))
    return pow(base, exponent, modulus)


if __name__ == "__main__":
    print(tetration_mod(1777, 1855, 10 ** 8))
