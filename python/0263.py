"""
Project Euler Problem 263: An Engineers' Dream Come True
https://projecteuler.net/problem=263

Find the sum of the first four engineers' paradises.

Answer: 2039506520
"""
from math import isqrt

import numpy as np


def primes_through(limit: int) -> np.ndarray:
    flags = np.ones(limit + 1, dtype=np.bool_)
    flags[:2] = False
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime::prime] = False
    return np.flatnonzero(flags)


def is_practical(number: int, primes: np.ndarray, cache: dict[int, bool]) -> bool:
    if number in cache:
        return cache[number]
    if number == 1:
        return True
    if number % 2:
        cache[number] = False
        return False

    remainder = number
    divisor_sum = 1
    for value in primes:
        prime = int(value)
        if prime * prime > remainder:
            break
        if remainder % prime:
            continue
        if prime > divisor_sum + 1:
            cache[number] = False
            return False
        power = 1
        geometric_sum = 1
        while remainder % prime == 0:
            remainder //= prime
            power *= prime
            geometric_sum += power
        divisor_sum *= geometric_sum
    if remainder > 1 and remainder > divisor_sum + 1:
        cache[number] = False
        return False
    cache[number] = True
    return True


def engineers_paradises(count: int) -> list[int]:
    base_primes = primes_through(50_000)
    practical_cache: dict[int, bool] = {}
    results = []
    carry = np.empty(0, dtype=np.int64)
    lower = 2
    segment_size = 20_000_000

    while len(results) < count:
        upper = lower + segment_size
        if isqrt(upper) >= base_primes[-1]:
            raise ValueError("base-prime sieve is too small")
        flags = np.ones(upper - lower, dtype=np.bool_)
        for value in base_primes:
            prime = int(value)
            if prime * prime >= upper:
                break
            start = max(prime * prime, ((lower + prime - 1) // prime) * prime)
            flags[start - lower::prime] = False

        segment_primes = np.flatnonzero(flags).astype(np.int64) + lower
        consecutive = np.concatenate((carry, segment_primes))
        gaps = np.diff(consecutive)
        starts = np.flatnonzero(
            (gaps[:-2] == 6) & (gaps[1:-1] == 6) & (gaps[2:] == 6)
        )
        for start in starts:
            center = int(consecutive[start + 1] + 3)
            if center % 4:
                continue
            if all(
                is_practical(center + offset, base_primes, practical_cache)
                for offset in (-8, -4, 0, 4, 8)
            ):
                results.append(center)
                if len(results) == count:
                    break
        carry = consecutive[-3:]
        lower = upper
    return results


if __name__ == "__main__":
    print(sum(engineers_paradises(4)))
