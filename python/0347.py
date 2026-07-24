"""
Project Euler Problem 347: Largest Integer Divisible by Two Primes
https://projecteuler.net/problem=347

Find S(10,000,000).

Answer: 11109800204052
"""

from math import isqrt


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * (
                (limit - start) // prime + 1
            )
    return [
        value for value in range(2, limit + 1)
        if sieve[value]
    ]


def largest_two_prime_sum(limit: int) -> int:
    primes = primes_through(limit // 2)
    total = 0
    for first_index, first in enumerate(primes):
        if first * first > limit:
            break
        for second in primes[first_index + 1:]:
            if first * second > limit:
                break
            maximum = 0
            first_power = first
            while first_power * second <= limit:
                value = first_power * second
                while value * second <= limit:
                    value *= second
                maximum = max(maximum, value)
                first_power *= first
            total += maximum
    return total


if __name__ == "__main__":
    print(largest_two_prime_sum(10_000_000))
