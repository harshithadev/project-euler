"""
Project Euler Problem 545: Faulhaber's Formulas
https://projecteuler.net/problem=545

Find F(100000) for denominator 20010.

Answer: 921107572
"""

from math import gcd, isqrt

BASE = 308
ALLOWED_PRIMES = {2, 3, 5, 23, 29}


def primes_through(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [n for n in range(2, limit + 1) if flags[n]]


def divisors(n):
    result = []
    for divisor in range(1, isqrt(n) + 1):
        if n % divisor == 0:
            result.append(divisor)
            if divisor * divisor != n:
                result.append(n // divisor)
    return result


def bernoulli_denominator(k):
    if k == 1:
        return 2
    if k & 1:
        return 1
    result = 1
    for prime in primes_through(k + 1):
        if k % (prime - 1) == 0:
            result *= prime
    return result


def invalid_multipliers(limit):
    invalid = bytearray(limit + 1)
    invalid[0] = 1
    small_primes = primes_through(isqrt(BASE * limit + 1) + 1)
    for common in divisors(BASE):
        flags = bytearray(b"\1") * (limit + 1)
        flags[0] = 0
        maximum_prime = common * limit + 1
        for prime in small_primes:
            if prime * prime > maximum_prime:
                break
            if common % prime == 0:
                continue
            first = -pow(common, -1, prime) % prime
            if first == 0:
                first = prime
            if common * first + 1 == prime:
                first += prime
            if first <= limit:
                flags[first : limit + 1 : prime] = b"\0" * (
                    (limit - first) // prime + 1
                )
        remaining = BASE // common
        for multiplier in range(1, limit + 1):
            if not flags[multiplier]:
                continue
            prime = common * multiplier + 1
            if prime in ALLOWED_PRIMES:
                continue
            forbidden = multiplier // gcd(multiplier, remaining)
            if forbidden > 1 and not invalid[forbidden]:
                invalid[forbidden : limit + 1 : forbidden] = b"\1" * (
                    (limit - forbidden) // forbidden + 1
                )
    return invalid


def faulhaber_index(index):
    invalid = invalid_multipliers(4_000_000)
    count = 0
    for multiplier in range(1, len(invalid)):
        if not invalid[multiplier]:
            count += 1
            if count == index:
                return BASE * multiplier
    raise ValueError("search bound exhausted")


if __name__ == "__main__":
    assert bernoulli_denominator(4) == 30
    assert bernoulli_denominator(308) == 20010
    assert faulhaber_index(1) == 308
    assert faulhaber_index(10) == 96404
    print(faulhaber_index(100_000))
