"""
Project Euler Problem 200: Prime-proof Squbes
https://projecteuler.net/problem=200

Find the 200th prime-proof sqube containing the substring "200".

Answer: 229161792008
"""
from bisect import bisect_right
from math import isqrt

from sympy import isprime, primerange


def is_prime_proof(number: int) -> bool:
    digits = list(str(number))
    for index, original in enumerate(digits):
        for replacement in "0123456789":
            if replacement == original:
                continue
            changed = digits.copy()
            changed[index] = replacement
            if isprime(int("".join(changed))):
                return False
    return True


def prime_proof_sqube(index: int, search_limit: int = 10 ** 12) -> int:
    """Return the requested one-indexed sqube below a sufficient search limit."""
    primes = list(primerange(2, isqrt(search_limit // 8) + 1))
    matches = []

    for cubed_prime in primes:
        cube = cubed_prime ** 3
        if 4 * cube > search_limit:
            break
        largest_squared_prime = isqrt(search_limit // cube)
        for squared_prime in primes[:bisect_right(primes, largest_squared_prime)]:
            if squared_prime == cubed_prime:
                continue
            sqube = squared_prime * squared_prime * cube
            if "200" in str(sqube) and is_prime_proof(sqube):
                matches.append(sqube)

    matches.sort()
    if len(matches) < index:
        raise ValueError("search limit is too small")
    return matches[index - 1]


if __name__ == "__main__":
    print(prime_proof_sqube(200))
