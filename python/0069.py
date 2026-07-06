"""
Project Euler Problem 69: Totient Maximum
https://projecteuler.net/problem=69

Find n <= 1,000,000 for which n / phi(n) is maximum.

Answer: 510510
"""


def totient_maximum(limit: int) -> int:
    """n/phi(n) = prod p/(p-1) over distinct primes p | n, maximised by
    packing in as many small distinct primes as possible: the answer is the
    largest primorial <= limit."""
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23]
    n = 1
    for p in primes:
        if n * p > limit:
            return n
        n *= p
    return n


if __name__ == "__main__":
    print(totient_maximum(1_000_000))
