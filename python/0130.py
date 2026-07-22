"""
Project Euler Problem 130: Composites with Prime Repunit Property
https://projecteuler.net/problem=130

Sum the first twenty-five composite n coprime to ten for which A(n), the
shortest divisible repunit length, divides n-1.

Answer: 149253
"""
from math import gcd

from sympy import isprime


def repunit_length(divisor: int) -> int:
    remainder = 1 % divisor
    length = 1
    while remainder:
        remainder = (10 * remainder + 1) % divisor
        length += 1
    return length


def composite_repunit_sum(count: int) -> int:
    """Test only composite numbers coprime to ten and build A(n) from modular
    remainders, never materializing the repunit itself."""
    found = []
    number = 3
    while len(found) < count:
        if gcd(number, 10) == 1 and not isprime(number):
            if (number - 1) % repunit_length(number) == 0:
                found.append(number)
        number += 2
    return sum(found)


if __name__ == "__main__":
    print(composite_repunit_sum(25))
