"""
Project Euler Problem 187: Semiprimes
https://projecteuler.net/problem=187

Count integers below 10^8 with exactly two prime factors, with multiplicity.

Answer: 17427258
"""
from array import array
from bisect import bisect_right
from math import isqrt


def primes_through(limit: int) -> array:
    """Return primes in an odd-only sieve."""
    size = (limit + 1) // 2
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0
    for prime in range(3, isqrt(limit) + 1, 2):
        if sieve[prime // 2]:
            start = prime * prime // 2
            count = (size - 1 - start) // prime + 1
            sieve[start::prime] = b"\0" * count
    primes = array("I", [2])
    primes.extend(2 * index + 1 for index, present in enumerate(sieve) if present)
    return primes


def semiprime_count(limit: int) -> int:
    primes = primes_through((limit - 1) // 2)
    total = 0
    for index, prime in enumerate(primes):
        if prime * prime >= limit:
            break
        total += bisect_right(primes, (limit - 1) // prime) - index
    return total


if __name__ == "__main__":
    print(semiprime_count(100_000_000))
