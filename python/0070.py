"""
Project Euler Problem 70: Totient Permutation
https://projecteuler.net/problem=70

Find n, 1 < n < 10^7, where phi(n) is a permutation of n and n/phi(n) is
minimised.

Answer: 8319823
"""
from sympy import primerange


def totient_permutation(limit: int) -> int:
    """To minimise n/phi(n), n should be a product of two primes near
    sqrt(limit): phi(pq) = (p-1)(q-1) and the ratio approaches 1. Search
    prime pairs around sqrt(10^7) only."""
    primes = list(primerange(2000, 6000))  # window straddling sqrt(10^7) ~ 3163
    best_n, best_ratio = 0, float("inf")
    for i, p in enumerate(primes):
        for q in primes[i:]:
            n = p * q
            if n >= limit:
                break
            phi = (p - 1) * (q - 1)
            if sorted(str(n)) == sorted(str(phi)) and n / phi < best_ratio:
                best_n, best_ratio = n, n / phi
    return best_n


if __name__ == "__main__":
    print(totient_permutation(10_000_000))
