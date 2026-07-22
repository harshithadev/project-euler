"""
Project Euler Problem 136: Singleton Difference
https://projecteuler.net/problem=136

Count n below fifty million having exactly one representation as
x^2-y^2-z^2 for consecutive arithmetic-progression terms x>y>z.

Answer: 2544559
"""
from math import isqrt


def singleton_difference_count(limit: int) -> int:
    """Factoring the progression equation classifies singleton n as primes
    p=3 mod 4, 4p, or 16p.  Count those disjoint prime families directly."""
    sieve = bytearray(b"\x01") * ((limit + 1) // 2)
    sieve[0] = 0
    for prime in range(3, isqrt(limit - 1) + 1, 2):
        if sieve[prime // 2]:
            start = prime * prime // 2
            count = (len(sieve) - 1 - start) // prime + 1
            sieve[start::prime] = b"\x00" * count

    def primes_below(bound: int) -> int:
        return (bound > 2) + sum(sieve[1:bound // 2])

    primes_three_mod_four = sum(sieve[1::2])
    return primes_three_mod_four + primes_below((limit + 3) // 4) + primes_below((limit + 15) // 16)


if __name__ == "__main__":
    print(singleton_difference_count(50_000_000))
