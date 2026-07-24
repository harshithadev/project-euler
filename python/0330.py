"""
Project Euler Problem 330: Euler's Number
https://projecteuler.net/problem=330

Find A(10^9) + B(10^9) modulo 77,777,777.

Answer: 15955822
"""

from math import comb, factorial


MODULUS = 77_777_777
PRIME_FACTORS = (7, 11, 73, 101, 137)


def exact_coefficients(limit: int) -> tuple[list[int], list[int]]:
    coefficients_a = [0] * (limit + 1)
    coefficients_b = [0] * (limit + 1)
    coefficients_a[0] = 1
    coefficients_b[0] = -1
    for n in range(1, limit + 1):
        n_factorial = factorial(n)
        coefficients_a[n] = n_factorial + sum(
            comb(n, k) * coefficients_a[k] for k in range(n)
        )
        tail = sum(
            n_factorial // factorial(k) for k in range(n + 1)
        )
        coefficients_b[n] = sum(
            comb(n, k) * coefficients_b[k] for k in range(n)
        ) - tail
    return coefficients_a, coefficients_b


def _coefficient_sum_mod_prime(index: int, prime: int) -> int:
    inverse_two = pow(2, -1, prime)
    polynomial = [0] * prime
    previous_power = 1
    for value in range(1, prime):
        current_power = previous_power * inverse_two % prime
        polynomial[value] = (
            current_power - previous_power
        ) % prime
        previous_power = current_power

    exponential_coefficients = [0] * (prime - 1)
    for exponent in range(prime - 1):
        exponential_coefficients[exponent] = sum(
            polynomial[value] * pow(value, exponent, prime)
            for value in range(1, prime)
        ) % prime

    lowest_digit = index % prime
    result = 0
    falling_factorial = 1
    for degree in range(lowest_digit + 1):
        if degree:
            falling_factorial *= lowest_digit - degree + 1
            falling_factorial %= prime
        exponent = (index - degree) % (prime - 1)
        result += (
            falling_factorial
            * exponential_coefficients[exponent]
        )
    return result % prime


def _chinese_remainder(residues: list[int],
                       moduli: tuple[int, ...]) -> int:
    result = 0
    combined_modulus = 1
    for residue, modulus in zip(residues, moduli):
        multiplier = (
            (residue - result)
            * pow(combined_modulus, -1, modulus)
        ) % modulus
        result += combined_modulus * multiplier
        combined_modulus *= modulus
    return result % combined_modulus


def coefficient_sum(index: int) -> int:
    residues = [
        _coefficient_sum_mod_prime(index, prime)
        for prime in PRIME_FACTORS
    ]
    return _chinese_remainder(residues, PRIME_FACTORS)


if __name__ == "__main__":
    print(coefficient_sum(10 ** 9))
