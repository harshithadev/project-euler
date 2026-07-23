"""
Project Euler Problem 234: Semidivisible Numbers
https://projecteuler.net/problem=234

Sum the semidivisible numbers not exceeding 999,966,663,333.

Answer: 1259187438574927161
"""
from math import isqrt


def primes_through_next(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 100)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(len(sieve) - 1) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * ((len(sieve) - 1 - start) // prime + 1)
    return [number for number, flag in enumerate(sieve) if flag]


def multiple_sum(divisor: int, low: int, high: int) -> int:
    first = (low + divisor - 1) // divisor
    last = high // divisor
    if first > last:
        return 0
    return divisor * (first + last) * (last - first + 1) // 2


def semidivisible_sum(limit: int) -> int:
    primes = primes_through_next(isqrt(limit) + 1)
    total = 0
    for lower, upper in zip(primes, primes[1:]):
        low = lower * lower + 1
        high = min(limit, upper * upper - 1)
        if low > limit:
            break
        total += multiple_sum(lower, low, high)
        total += multiple_sum(upper, low, high)
        total -= 2 * multiple_sum(lower * upper, low, high)
    return total


if __name__ == "__main__":
    print(semidivisible_sum(999_966_663_333))
