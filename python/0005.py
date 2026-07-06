"""
Project Euler Problem 5: Smallest Multiple
https://projecteuler.net/problem=5

Find the smallest positive number that is evenly divisible by all of the
numbers from 1 to 20.

Answer: 232792560
"""
from math import gcd


def smallest_multiple(limit: int) -> int:
    """The answer is lcm(1..limit); build it incrementally via lcm(a, b) =
    a * b // gcd(a, b) rather than factoring each number by hand."""
    result = 1
    for n in range(2, limit + 1):
        result = result * n // gcd(result, n)
    return result


if __name__ == "__main__":
    print(smallest_multiple(20))
