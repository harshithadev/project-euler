"""
Project Euler Problem 176: Common Cathetus Right-angled Triangles
https://projecteuler.net/problem=176

Find the smallest cathetus belonging to exactly 47,547 integer triangles.

Answer: 96818198400000
"""
from math import isqrt


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)


def multiplicative_partitions(
    remaining: int,
    maximum_factor: int,
) -> list[list[int]]:
    if remaining == 1:
        return [[]]
    choices = []
    divisors = []
    for divisor in range(3, isqrt(remaining) + 1, 2):
        if remaining % divisor == 0:
            if divisor <= maximum_factor:
                divisors.append(divisor)
            paired = remaining // divisor
            if paired != divisor and paired <= maximum_factor:
                divisors.append(paired)
    if remaining <= maximum_factor:
        divisors.append(remaining)
    for factor in set(divisors):
        for rest in multiplicative_partitions(remaining // factor, factor):
            choices.append([factor] + rest)
    return choices


def minimum_cathetus(triangle_count: int) -> int:
    """Minimize n where the appropriate square has 2*count+1 divisors."""
    divisor_target = 2 * triangle_count + 1
    best = None
    for factors in multiplicative_partitions(divisor_target, divisor_target):
        exponents = [(factor - 1) // 2 for factor in factors]
        if len(exponents) > len(PRIMES) - 1:
            raise OverflowError("extend the prime table")

        # For even n, factor pairs of (n/2)^2 are relevant.
        even_candidate = 2
        for prime, exponent in zip(PRIMES, exponents):
            even_candidate *= prime ** exponent

        # Odd n uses n^2 directly and cannot contain the prime 2.
        odd_candidate = 1
        for prime, exponent in zip(PRIMES[1:], exponents):
            odd_candidate *= prime ** exponent

        candidate = min(even_candidate, odd_candidate)
        if best is None or candidate < best:
            best = candidate
    return best


if __name__ == "__main__":
    print(minimum_cathetus(47_547))
