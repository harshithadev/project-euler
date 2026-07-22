"""
Project Euler Problem 123: Prime Square Remainders
https://projecteuler.net/problem=123

Find the first prime index n for which (p_n-1)^n + (p_n+1)^n modulo p_n^2
exceeds ten billion.

Answer: 21035
"""
from sympy import primerange


def first_prime_remainder_over(target: int) -> int:
    """For odd n the binomial terms collapse to 2*n*p_n modulo p_n^2;
    even indices cannot supply the first large remainder."""
    for index, prime in enumerate(primerange(2, 10 ** 7), start=1):
        if index % 2 and 2 * index * prime > target:
            return index
    raise ValueError("prime search bound was too small")


if __name__ == "__main__":
    print(first_prime_remainder_over(10 ** 10))
