"""
Project Euler Problem 282: The Ackermann Function
https://projecteuler.net/problem=282

Compute sum(A(n,n), n=0..6) modulo 14^8.

Answer: 1098988351
"""
from functools import lru_cache
from math import gcd


MODULUS = 14 ** 8


def _factorization(value: int):
    factors = []
    divisor = 2
    while divisor * divisor <= value:
        exponent = 0
        while value % divisor == 0:
            value //= divisor
            exponent += 1
        if exponent:
            factors.append((divisor, exponent))
        divisor = 3 if divisor == 2 else divisor + 2
    if value > 1:
        factors.append((value, 1))
    return factors


@lru_cache(maxsize=None)
def carmichael(value: int) -> int:
    result = 1
    for prime, exponent in _factorization(value):
        if prime == 2 and exponent >= 3:
            component = 2 ** (exponent - 2)
        else:
            component = (prime - 1) * prime ** (exponent - 1)
        result = result // gcd(result, component) * component
    return result


def _tower_at_least(height: int, bound: int) -> bool:
    if bound <= 1:
        return True
    value = 2
    for _ in range(1, height):
        if value >= 60:
            return True
        value = 2 ** value
        if value >= bound:
            return True
    return value >= bound


@lru_cache(maxsize=None)
def tetration_mod(height: int, modulus: int) -> int:
    """Return the height-level power tower of twos modulo modulus."""
    if modulus == 1:
        return 0
    if height == 1:
        return 2 % modulus

    odd_modulus = modulus
    power_of_two = 1
    while odd_modulus % 2 == 0:
        odd_modulus //= 2
        power_of_two *= 2

    if power_of_two > 1:
        exponent_bound = power_of_two.bit_length() - 1
        if _tower_at_least(height - 1, exponent_bound):
            even_residue = 0
        else:
            exponent = 2
            for _ in range(2, height):
                exponent = 2 ** exponent
            even_residue = pow(2, exponent, power_of_two)
        if odd_modulus == 1:
            return even_residue

    odd_residue = pow(
        2, tetration_mod(height - 1, carmichael(odd_modulus)), odd_modulus,
    )
    if power_of_two == 1:
        return odd_residue

    # Combine the residues modulo the coprime even and odd parts.
    correction = (
        (odd_residue - even_residue)
        * pow(power_of_two, -1, odd_modulus)
    ) % odd_modulus
    return (even_residue + power_of_two * correction) % modulus


def ackermann_diagonal_sum(modulus: int = MODULUS) -> int:
    # A(0,0)..A(3,3) are 1,3,7,61 and A(4,4)=2^^7-3.  The tetration
    # heights in A(5,5) and A(6,6) are enormous, so both use the eventual
    # fixed residue of the modular tetration sequence.
    fixed = tetration_mod(1, modulus)
    for height in range(2, 61):
        following = tetration_mod(height, modulus)
        if following == fixed:
            break
        fixed = following
    return (1 + 3 + 7 + 61 + tetration_mod(7, modulus) - 3
            + 2 * (fixed - 3)) % modulus


if __name__ == "__main__":
    print(ackermann_diagonal_sum())
