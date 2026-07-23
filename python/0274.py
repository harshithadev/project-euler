"""
Project Euler Problem 274: Divisibility Multipliers
https://projecteuler.net/problem=274

Sum the divisibility multipliers for primes below 10^7 coprime to 10.

Answer: 1601912348822
"""
from sympy import primerange


def divisibility_multiplier_sum(limit: int) -> int:
    # Since n=10a+b, multiplying its congruence by 10^{-1} shows that the
    # unique multiplier is precisely the inverse of 10 modulo p.
    return sum(pow(10, -1, prime) for prime in primerange(3, limit) if prime != 5)


if __name__ == "__main__":
    print(divisibility_multiplier_sum(10 ** 7))
