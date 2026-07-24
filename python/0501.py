"""
Project Euler Problem 501: Eight Divisors
https://projecteuler.net/problem=501

Count integers at most 10^12 with exactly eight divisors.

Answer: 197912312715
"""

from bisect import bisect_right
from math import isqrt


def integer_root(number, exponent):
    root = int(number ** (1 / exponent))
    while (root + 1) ** exponent <= number:
        root += 1
    while root**exponent > number:
        root -= 1
    return root


class PrimeCounter:
    def __init__(self, limit):
        self.limit = limit
        self.root = isqrt(limit)
        flags = bytearray(b"\1") * (self.root + 1)
        flags[:2] = b"\0\0"
        for prime in range(2, isqrt(self.root) + 1):
            if flags[prime]:
                flags[prime * prime :: prime] = b"\0" * (
                    (self.root - prime * prime) // prime + 1
                )
        self.primes = [
            value for value in range(2, self.root + 1) if flags[value]
        ]
        small = [max(0, value - 1) for value in range(self.root + 1)]
        large = [0] + [
            limit // divisor - 1 for divisor in range(1, self.root + 1)
        ]
        for prime in self.primes:
            before = small[prime - 1]
            for divisor in range(
                1, min(self.root, limit // (prime * prime)) + 1
            ):
                product = prime * divisor
                large[divisor] -= (
                    large[product]
                    if product <= self.root
                    else small[limit // product]
                ) - before
            for value in range(self.root, prime * prime - 1, -1):
                small[value] -= small[value // prime] - before
        self.small = small
        self.large = large

    def count(self, value):
        if value < 2:
            return 0
        return (
            self.small[value]
            if value <= self.root
            else self.large[self.limit // value]
        )


def eight_divisors(limit):
    counter = PrimeCounter(limit)
    primes = counter.primes
    cube_root = integer_root(limit, 3)
    total = 0
    for first_index, first in enumerate(
        primes[: bisect_right(primes, cube_root)]
    ):
        for second_index in range(
            first_index + 1,
            bisect_right(primes, isqrt(limit // first)),
        ):
            second = primes[second_index]
            maximum_third = limit // (first * second)
            if maximum_third <= second:
                break
            total += counter.count(maximum_third) - second_index - 1
    for prime in primes[: bisect_right(primes, cube_root)]:
        total += counter.count(limit // prime**3)
    total -= counter.count(integer_root(limit, 4))
    total += counter.count(integer_root(limit, 7))
    return total


if __name__ == "__main__":
    assert eight_divisors(100) == 10
    assert eight_divisors(1000) == 180
    assert eight_divisors(10**6) == 224427
    print(eight_divisors(10**12))
