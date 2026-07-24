"""
Project Euler Problem 455: Powers with Trailing Digits
https://projecteuler.net/problem=455

Sum f(n) for 2 <= n <= 10^6.

Answer: 450186511399999
"""

from numba import njit


MODULUS = 10**9


@njit
def modular_power(base, exponent):
    result = 1
    while exponent:
        if exponent & 1:
            result = result * base % MODULUS
        base = base * base % MODULUS
        exponent //= 2
    return result


@njit
def fixed_exponent(base):
    exponent = base
    while True:
        next_exponent = modular_power(base, exponent)
        if next_exponent == 0 or next_exponent == exponent:
            return next_exponent
        exponent = next_exponent


@njit(cache=True)
def trailing_power_sum(limit):
    result = 0
    for base in range(2, limit + 1):
        result += fixed_exponent(base)
    return result


if __name__ == "__main__":
    assert fixed_exponent(4) == 411728896
    assert fixed_exponent(10) == 0
    assert fixed_exponent(157) == 743757
    assert trailing_power_sum(1000) == 442530011399
    print(trailing_power_sum(10**6))
