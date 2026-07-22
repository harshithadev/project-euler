"""
Project Euler Problem 131: Prime Cube Partnership
https://projecteuler.net/problem=131

Count primes below one million for which n^3 + n^2*p is a cube for some
positive integer n.

Answer: 173
"""
from sympy import isprime


def prime_cube_partnership_count(limit: int) -> int:
    """Adjacent cubes give the only primitive construction, so candidates are
    (k+1)^3-k^3 = 3k^2+3k+1; test these until they reach the limit."""
    count = 0
    k = 1
    while (prime := 3 * k * k + 3 * k + 1) < limit:
        count += isprime(prime)
        k += 1
    return count


if __name__ == "__main__":
    print(prime_cube_partnership_count(1_000_000))
