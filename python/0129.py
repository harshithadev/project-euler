"""
Project Euler Problem 129: Repunit Divisibility
https://projecteuler.net/problem=129

Find the least n coprime to 10 for which the shortest repunit divisible by n
has more than one million digits.

Answer: 1000023
"""
from math import gcd


def repunit_length(divisor: int) -> int:
    remainder = 1 % divisor
    length = 1
    while remainder:
        remainder = (10 * remainder + 1) % divisor
        length += 1
    return length


def first_repunit_length_over(target: int) -> int:
    """A(n) cannot exceed n, so begin above the threshold and test only
    numbers coprime to ten using modular remainders instead of huge repunits."""
    number = target + 1
    while gcd(number, 10) != 1 or repunit_length(number) <= target:
        number += 1
    return number


if __name__ == "__main__":
    print(first_repunit_length_over(1_000_000))
