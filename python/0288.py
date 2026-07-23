"""
Project Euler Problem 288: An Enormous Factorial
https://projecteuler.net/problem=288

Find the p-adic factorial valuation NF(61,10^7), modulo 61^10.

Answer: 605857431263981935
"""
from numba import njit


@njit
def enormous_factorial_valuation(prime: int, iterations: int,
                                 exponent: int) -> int:
    modulus = prime ** exponent
    random_state = 290797
    geometric_sum = 0
    power = 1
    total = 0
    for index in range(iterations + 1):
        digit = random_state % prime
        if index:
            geometric_sum = (geometric_sum + power) % modulus
            power = power * prime % modulus
        # Legendre's formula, after exchanging its two sums, assigns base-p
        # digit T_n the multiplier 1+p+...+p^(n-1).
        total = (total + digit * geometric_sum) % modulus
        random_state = random_state * random_state % 50515093
    return total


if __name__ == "__main__":
    print(enormous_factorial_valuation(61, 10_000_000, 10))
