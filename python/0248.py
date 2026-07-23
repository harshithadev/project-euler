"""
Project Euler Problem 248: Euler's Totient Function Equals 13!
https://projecteuler.net/problem=248

Find the 150,000th positive integer n for which phi(n)=13!.

Answer: 23507044290
"""
from functools import cache
from math import factorial

from sympy import divisors, isprime


@cache
def inverse_totients(remaining: int, minimum_prime: int) -> tuple[int, ...]:
    results = [1] if remaining == 1 else []

    # If p divides n then p-1 divides phi(n), so every possible p is one more
    # than a divisor of the remaining target.  Increasing p prevents duplicates.
    for divisor in divisors(remaining):
        prime = int(divisor + 1)
        if prime < minimum_prime or not isprime(prime):
            continue
        contribution = int(divisor)
        prime_power = prime
        while remaining % contribution == 0:
            for tail in inverse_totients(remaining // contribution, prime + 1):
                results.append(prime_power * tail)
            contribution *= prime
            prime_power *= prime
    return tuple(results)


def inverse_totient(index: int, target: int) -> int:
    values = sorted(inverse_totients(target, 2))
    return values[index - 1]


if __name__ == "__main__":
    print(inverse_totient(150_000, factorial(13)))
