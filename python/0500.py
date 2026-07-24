"""
Project Euler Problem 500: Problem 500!!!
https://projecteuler.net/problem=500

Find the smallest number with 2^500500 divisors modulo 500500507.

Answer: 35407281
"""

from heapq import heapify, heappop, heappush
from math import isqrt


def primes_up_to(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [value for value in range(2, limit + 1) if flags[value]]


def minimum_number(choices, modulus):
    candidates = primes_up_to(7_400_000)[:choices]
    heapify(candidates)
    result = 1
    for _ in range(choices):
        value = heappop(candidates)
        result = result * (value % modulus) % modulus
        heappush(candidates, value * value)
    return result


if __name__ == "__main__":
    print(minimum_number(500500, 500500507))
