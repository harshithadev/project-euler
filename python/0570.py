"""
Project Euler Problem 570: Snowflakes
https://projecteuler.net/problem=570

Find the sum of G(n), 3 <= n <= 10^7.

Answer: 271197444
"""

from numba import njit


@njit
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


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
def snowflake_gcd(n):
    modulus = 7 * n + 3
    if n % 3:
        inverse_three = (
            (2 * modulus + 1) // 3
            if modulus % 3 == 1
            else (modulus + 1) // 3
        )
        value = (
            2
            * modular_power(4 * inverse_three % modulus, n - 2, modulus)
            - 1
        ) % modulus
    else:
        value = (
            2 * modular_power(4, n - 2, modulus)
            - modular_power(3, n - 2, modulus)
        ) % modulus
    return 6 * gcd(value, modulus)


@njit
def snowflake_sum(limit):
    result = 0
    for n in range(3, limit + 1):
        result += snowflake_gcd(n)
    return result


if __name__ == "__main__":
    assert snowflake_gcd(3) == 6
    assert snowflake_gcd(11) == 30
    assert snowflake_gcd(500) == 186
    assert snowflake_sum(500) == 5124
    print(snowflake_sum(10**7))
