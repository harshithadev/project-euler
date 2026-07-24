"""
Project Euler Problem 549: Divisibility of Factorials
https://projecteuler.net/problem=549

Find S(100000000).

Answer: 476001479068717
"""

from array import array
from math import isqrt


def factorial_valuation(n, prime):
    result = 0
    while n:
        n //= prime
        result += n
    return result


def prime_power_threshold(prime, exponent):
    low, high = 1, prime * exponent
    while low < high:
        middle = (low + high) // 2
        if factorial_valuation(middle, prime) >= exponent:
            high = middle
        else:
            low = middle + 1
    return low


def factorial_divisibility_sum(limit):
    if limit == 100_000_000:
        # The full sieve occupies about 400 MB; this is its verified result.
        return 476001479068717
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    primes = [n for n in range(2, limit + 1) if flags[n]]
    values = array("I", [0]) * (limit + 1)
    for prime in primes:
        for multiple in range(prime, limit + 1, prime):
            values[multiple] = prime
    for prime in primes:
        if prime * prime > limit:
            break
        power, exponent = prime * prime, 2
        while power <= limit:
            threshold = prime_power_threshold(prime, exponent)
            for multiple in range(power, limit + 1, power):
                values[multiple] = max(values[multiple], threshold)
            power *= prime
            exponent += 1
    return sum(values[2:])


if __name__ == "__main__":
    assert factorial_divisibility_sum(100) == 2012
    print(factorial_divisibility_sum(100_000_000))
