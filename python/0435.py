"""
Project Euler Problem 435: Polynomials of Fibonacci Numbers
https://projecteuler.net/problem=435

Find sum(F_(10^15)(x), x=0..100) modulo 15!.

Answer: 252541322550
"""

from math import factorial


MODULUS = factorial(15)


def fibonacci_mod(index: int, modulus: int) -> int:
    def pair(n):
        if n == 0:
            return 0, 1
        first, second = pair(n // 2)
        doubled = first * (2 * second - first) % modulus
        adjacent = (first * first + second * second) % modulus
        if n & 1:
            return adjacent, (doubled + adjacent) % modulus
        return doubled, adjacent

    return pair(index)[0]


def fibonacci_polynomial(index: int, value: int, modulus: int) -> int:
    denominator = value * value + value - 1
    enlarged = modulus * denominator
    numerator = (
        fibonacci_mod(index + 1, enlarged)
        * pow(value, index + 1, enlarged)
        + fibonacci_mod(index, enlarged)
        * pow(value, index + 2, enlarged)
        - value
    ) % enlarged
    return numerator // denominator


def polynomial_sum(index: int, maximum: int, modulus: int) -> int:
    return sum(
        fibonacci_polynomial(index, value, modulus)
        for value in range(maximum + 1)
    ) % modulus


if __name__ == "__main__":
    assert fibonacci_polynomial(7, 11, 10**12) == 268357683
    print(polynomial_sum(10**15, 100, MODULUS))
