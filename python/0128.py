"""
Project Euler Problem 128: Hexagonal Tile Differences
https://projecteuler.net/problem=128

Find the 2000th hexagonal-grid tile having exactly three prime differences
from its six neighbours.

Answer: 14516824220
"""
from sympy import isprime


def hexagonal_prime_difference_tile(target: int) -> int:
    """Only the first and last tile of a ring can reach three prime
    differences; their six differences reduce to two triples of linear forms."""
    if target == 1:
        return 1
    found = 1
    ring = 1
    while True:
        if all(isprime(value) for value in (6 * ring - 1, 6 * ring + 1, 12 * ring + 5)):
            found += 1
            if found == target:
                return 3 * ring * (ring - 1) + 2
        if ring > 1 and all(isprime(value) for value in (6 * ring - 1, 6 * ring + 5, 12 * ring - 7)):
            found += 1
            if found == target:
                return 3 * ring * (ring + 1) + 1
        ring += 1


if __name__ == "__main__":
    print(hexagonal_prime_difference_tile(2000))
