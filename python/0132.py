"""
Project Euler Problem 132: Large Repunit Factors
https://projecteuler.net/problem=132

Sum the first forty prime factors of the repunit R(10^9).

Answer: 843296
"""
from sympy import primerange


def repunit_prime_factor_sum(length: int, count: int) -> int:
    """A prime p divides R(k) exactly when 10^k is one modulo 9p.  Modular
    exponentiation tests candidates without constructing R(k)."""
    factors = []
    for prime in primerange(2, 10 ** 7):
        if prime not in (2, 5) and pow(10, length, 9 * prime) == 1:
            factors.append(prime)
            if len(factors) == count:
                return sum(factors)
    raise ValueError("prime search bound was too small")


if __name__ == "__main__":
    print(repunit_prime_factor_sum(10 ** 9, 40))
