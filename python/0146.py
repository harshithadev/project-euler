"""
Project Euler Problem 146: Investigating a Prime Pattern
https://projecteuler.net/problem=146

Sum n below 150 million for which n^2+1,3,7,9,13,27 are consecutive primes.

Answer: 676333270
"""
from sympy import isprime

PRIME_OFFSETS = (1, 3, 7, 9, 13, 27)
COMPOSITE_OFFSETS = (5, 11, 15, 17, 19, 21, 23, 25)


def prime_pattern_sum(limit: int) -> int:
    """Build a wheel modulo 2*3*5*7*11*13 that rejects impossible residues,
    apply more small-prime filters, then primality-test the sparse survivors."""
    wheel_primes = (2, 3, 5, 7, 11, 13)
    wheel = 1
    for prime in wheel_primes:
        wheel *= prime
    residues = [
        number
        for number in range(wheel)
        if all((number * number + offset) % prime for prime in wheel_primes for offset in PRIME_OFFSETS)
    ]
    filter_primes = (17, 19, 23, 29, 31, 37, 41, 43)

    total = 0
    for base in range(0, limit, wheel):
        for residue in residues:
            number = base + residue
            if number == 0 or number >= limit:
                continue
            square = number * number
            if any((square + offset) % prime == 0 for prime in filter_primes for offset in PRIME_OFFSETS):
                continue
            if all(isprime(square + offset) for offset in PRIME_OFFSETS) and all(
                not isprime(square + offset) for offset in COMPOSITE_OFFSETS
            ):
                total += number
    return total


if __name__ == "__main__":
    print(prime_pattern_sum(150_000_000))
