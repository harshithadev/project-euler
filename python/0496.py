"""
Project Euler Problem 496: Incenter and Circumcenter of Triangle
https://projecteuler.net/problem=496

Find F(10^9).

Answer: 2042473533769142717
"""

from math import isqrt


def squarefree_divisors(number):
    primes = []
    candidate = 2
    remaining = number
    while candidate * candidate <= remaining:
        if remaining % candidate == 0:
            primes.append(candidate)
            while remaining % candidate == 0:
                remaining //= candidate
        candidate += 1
    if remaining > 1:
        primes.append(remaining)
    divisors = [(1, 1)]
    for prime in primes:
        divisors += [
            (divisor * prime, -coefficient * prime)
            for divisor, coefficient in divisors
        ]
    return divisors


def coprime_sum(divisors, limit):
    return sum(
        coefficient
        * (limit // divisor)
        * (limit // divisor + 1)
        // 2
        for divisor, coefficient in divisors
    )


def triangle_side_sum(limit):
    total = 0
    for first in range(1, isqrt(limit) + 2):
        divisors = squarefree_divisors(first)
        lower = first + 1
        upper = min(2 * first - 1, limit // first)
        quotient_limit = limit // first
        while lower <= upper:
            quotient = quotient_limit // lower
            end = min(upper, quotient_limit // quotient)
            second_sum = coprime_sum(divisors, end) - coprime_sum(
                divisors, lower - 1
            )
            total += (
                first * quotient * (quotient + 1) // 2 * second_sum
            )
            lower = end + 1
    return total


if __name__ == "__main__":
    assert triangle_side_sum(15) == 45
    print(triangle_side_sum(10**9))
