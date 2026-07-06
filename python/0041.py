"""
Project Euler Problem 41: Pandigital Prime
https://projecteuler.net/problem=41

What is the largest n-digit pandigital prime?

Answer: 7652413
"""
from itertools import permutations

from sympy import isprime


def largest_pandigital_prime() -> int:
    """8- and 9-digit pandigitals have digit sums 36 and 45 (divisible by 3),
    so only n <= 7 can be prime. Try permutations in descending order."""
    for n in (7, 6, 5, 4):
        for perm in permutations(range(n, 0, -1)):
            candidate = int("".join(map(str, perm)))
            if isprime(candidate):
                return candidate
    raise RuntimeError("unreachable")


if __name__ == "__main__":
    print(largest_pandigital_prime())
