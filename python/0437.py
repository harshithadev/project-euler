"""
Project Euler Problem 437: Fibonacci Primitive Roots
https://projecteuler.net/problem=437

Sum primes below 100,000,000 having a Fibonacci primitive root.

Answer: 74204709657207
"""

import numpy as np
from numba import njit


@njit
def modular_power(base: int, exponent: int, modulus: int) -> int:
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % modulus
        base = base * base % modulus
        exponent //= 2
    return result


@njit
def square_root_mod_five(prime: int) -> int:
    if prime % 4 == 3:
        return modular_power(5, (prime + 1) // 4, prime)
    odd_part = prime - 1
    power_two = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        power_two += 1
    nonresidue = 2
    while modular_power(
        nonresidue, (prime - 1) // 2, prime
    ) != prime - 1:
        nonresidue += 1
    coefficient = modular_power(nonresidue, odd_part, prime)
    root = modular_power(5, (odd_part + 1) // 2, prime)
    residue = modular_power(5, odd_part, prime)
    exponent = power_two
    while residue != 1:
        index = 1
        squared = residue * residue % prime
        while squared != 1:
            squared = squared * squared % prime
            index += 1
        adjustment = modular_power(
            coefficient, 1 << (exponent - index - 1), prime
        )
        root = root * adjustment % prime
        coefficient = adjustment * adjustment % prime
        residue = residue * coefficient % prime
        exponent = index
    return root


@njit
def is_primitive(candidate, prime, factors, factor_count):
    for index in range(factor_count):
        if modular_power(
            candidate, (prime - 1) // factors[index], prime
        ) == 1:
            return False
    return True


@njit(cache=True)
def fibonacci_root_prime_sum(limit: int):
    flags = np.ones(limit // 2 + 1, dtype=np.uint8)
    flags[0] = 0
    for prime in range(3, int(limit ** 0.5) + 1, 2):
        if flags[prime // 2]:
            for multiple in range(
                prime * prime, limit, 2 * prime
            ):
                flags[multiple // 2] = 0
    base_primes = np.empty(1300, dtype=np.int64)
    base_count = 0
    for prime in range(2, int(limit ** 0.5) + 2):
        if prime == 2 or (
            prime & 1 and flags[prime // 2]
        ):
            base_primes[base_count] = prime
            base_count += 1

    total = 5 if limit > 5 else 0
    count = 1 if limit > 5 else 0
    factors = np.empty(16, dtype=np.int64)
    for prime in range(3, limit, 2):
        if not flags[prime // 2] or prime % 5 not in (1, 4):
            continue
        remainder = prime - 1
        factor_count = 0
        for index in range(base_count):
            factor = base_primes[index]
            if factor * factor > remainder:
                break
            if remainder % factor == 0:
                factors[factor_count] = factor
                factor_count += 1
                while remainder % factor == 0:
                    remainder //= factor
        if remainder > 1:
            factors[factor_count] = remainder
            factor_count += 1
        square_root = square_root_mod_five(prime)
        inverse_two = (prime + 1) // 2
        first = (1 + square_root) * inverse_two % prime
        second = (1 - square_root) * inverse_two % prime
        if (
            is_primitive(first, prime, factors, factor_count)
            or is_primitive(second, prime, factors, factor_count)
        ):
            total += prime
            count += 1
    return total, count


if __name__ == "__main__":
    assert fibonacci_root_prime_sum(10_000) == (1480491, 323)
    print(fibonacci_root_prime_sum(100_000_000)[0])
