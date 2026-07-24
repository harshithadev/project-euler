"""
Project Euler Problem 565: Divisibility of Sum of Divisors
https://projecteuler.net/problem=565

Find S(10^11, 2017).

Answer: 2992480851924313898
"""

from bisect import bisect_right
from math import isqrt


def triangular(n):
    return n * (n + 1) // 2


def primes_through(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [n for n in range(2, limit + 1) if flags[n]]


def distinct_prime_factors(n):
    result, divisor = [], 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            result.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1 if divisor == 2 else 2
    if n > 1:
        result.append(n)
    return result


def multiplicative_order(base, modulus, factors):
    order = modulus - 1
    for factor in factors:
        while order % factor == 0 and pow(base, order // factor, modulus) == 1:
            order //= factor
    return order


def minus_one_primes(limit, modulus, small_primes):
    maximum_k = (limit + 1) // modulus
    flags = bytearray(b"\1") * (maximum_k + 1)
    flags[0] = 0
    for prime in small_primes:
        if prime == modulus:
            continue
        first = pow(modulus % prime, -1, prime)
        minimum = (prime * prime + modulus) // modulus
        if first < minimum:
            first += (minimum - first + prime - 1) // prime * prime
        if first <= maximum_k:
            flags[first : maximum_k + 1 : prime] = b"\0" * (
                (maximum_k - first) // prime + 1
            )
    return [
        modulus * k - 1 for k in range(1, maximum_k + 1) if flags[k]
    ]


def higher_power_events(limit, modulus, small_primes):
    factors = distinct_prime_factors(modulus - 1)
    events = []
    for prime in small_primes:
        if prime == modulus or prime % modulus == 1:
            continue
        order = multiplicative_order(prime % modulus, modulus, factors)
        power, exponent = 1, 0
        while power <= limit // prime:
            power *= prime
            exponent += 1
            if (exponent + 1) % order == 0:
                if not (order == 2 and exponent == 1):
                    events.append((prime, power))
    return sorted(events, key=lambda event: event[1])


def one_event(limit, prime, power):
    quotient = limit // power
    return power * (
        triangular(quotient) - prime * triangular(quotient // prime)
    )


def two_events(limit, p, p_power, q, q_power):
    base = p_power * q_power
    quotient = limit // base
    return base * (
        triangular(quotient)
        - p * triangular(quotient // p)
        - q * triangular(quotient // q)
        + p * q * triangular(quotient // (p * q))
    )


def divisor_sum_divisibility(limit, modulus):
    small = primes_through(isqrt(limit))
    linear = minus_one_primes(limit, modulus, small)
    higher = higher_power_events(limit, modulus, small)
    total = sum(one_event(limit, prime, prime) for prime in linear)
    total += sum(one_event(limit, prime, power) for prime, power in higher)
    for index, prime in enumerate(linear):
        if prime * prime > limit:
            break
        end = bisect_right(linear, limit // prime)
        for other in linear[index + 1 : end]:
            total -= two_events(limit, prime, prime, other, other)
    for prime, power in higher:
        for other in linear[: bisect_right(linear, limit // power)]:
            if other != prime:
                total -= two_events(limit, prime, power, other, other)
    for index, (prime, power) in enumerate(higher):
        for other, other_power in higher[index + 1 :]:
            if power * other_power > limit:
                break
            if prime != other:
                total -= two_events(
                    limit, prime, power, other, other_power
                )
    return total


if __name__ == "__main__":
    assert divisor_sum_divisibility(20, 7) == 49
    assert divisor_sum_divisibility(10**6, 2017) == 150850429
    assert (
        divisor_sum_divisibility(10**9, 2017) == 249652238344557
    )
    print(divisor_sum_divisibility(10**11, 2017))
