"""
Project Euler Problem 58: Spiral Primes
https://projecteuler.net/problem=58

Find the side length of the square spiral for which the ratio of primes
along both diagonals first falls below 10%.

Answer: 26241
"""
from sympy import isprime


def spiral_prime_side() -> int:
    """Ring with side s = 2k+1 adds corners s^2 - {0, s-1, 2(s-1), 3(s-1)};
    the last corner s^2 is never prime, so test the other three."""
    primes, total = 0, 1
    side = 1
    while True:
        side += 2
        sq = side * side
        for corner in (sq - side + 1, sq - 2 * side + 2, sq - 3 * side + 3):
            if isprime(corner):
                primes += 1
        total += 4
        if primes * 10 < total:
            return side


if __name__ == "__main__":
    print(spiral_prime_side())
