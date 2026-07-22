"""
Project Euler Problem 133: Repunit Nonfactors
https://projecteuler.net/problem=133

Sum primes below one hundred thousand that never divide a repunit R(10^n).

Answer: 453647705
"""
from sympy import n_order, primerange


def repunit_nonfactor_sum(limit: int) -> int:
    """A prime can divide some R(10^n) only when the order of 10 modulo 9p
    has no prime factors other than two and five."""
    total = 0
    for prime in primerange(2, limit):
        if prime in (2, 5):
            total += prime
            continue
        order = n_order(10, 9 * prime)
        while order % 2 == 0:
            order //= 2
        while order % 5 == 0:
            order //= 5
        if order != 1:
            total += prime
    return total


if __name__ == "__main__":
    print(repunit_nonfactor_sum(100_000))
