"""
Project Euler Problem 474: Last Digits of Divisors
https://projecteuler.net/problem=474

Find F(10^6, 65432) modulo 10^16+61.

Answer: 9690646731515010
"""

from math import gcd, isqrt


MODULUS = 10**16 + 61


def primes_up_to(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [value for value in range(2, limit + 1) if flags[value]]


def factorial_exponent(number, prime):
    result = 0
    while number:
        number //= prime
        result += number
    return result


def valuation(number, prime):
    result = 0
    while number % prime == 0:
        number //= prime
        result += 1
    return result


def brute_count(number, suffix):
    decimal_modulus = 10 ** len(str(suffix))
    residues = {1: 1}
    for prime in primes_up_to(number):
        powers = [1]
        for _ in range(factorial_exponent(number, prime)):
            powers.append(powers[-1] * prime % decimal_modulus)
        updated = {}
        for residue, count in residues.items():
            for power in powers:
                value = residue * power % decimal_modulus
                updated[value] = (updated.get(value, 0) + count) % MODULUS
        residues = updated
    return residues.get(suffix, 0)


def multiplier_cycles(units, index, multiplier, decimal_modulus):
    cycles = []
    seen = bytearray(len(units))
    for start in range(len(units)):
        if seen[start]:
            continue
        cycle = []
        position = start
        while not seen[position]:
            seen[position] = 1
            cycle.append(position)
            position = index[
                units[position] * multiplier % decimal_modulus
            ]
        cycles.append(cycle)
    return cycles


def apply_multiplier(dp, cycles, terms):
    result = [0] * len(dp)
    for cycle in cycles:
        length = len(cycle)
        turns, tail = divmod(terms, length)
        values = [dp[position] for position in cycle]
        full = turns * sum(values) % MODULUS
        window = sum(values[-offset % length] for offset in range(tail))
        for offset, position in enumerate(cycle):
            result[position] = (full + window) % MODULUS
            if tail:
                window += values[(offset + 1) % length]
                window -= values[(offset + 1 - tail) % length]
                window %= MODULUS
    return result


def divisor_count(number, suffix):
    digits = len(str(suffix))
    twos = valuation(suffix, 2)
    fives = valuation(suffix, 5)
    if twos >= digits or fives >= digits:
        return brute_count(number, suffix)
    fixed = 2**twos * 5**fives
    decimal_modulus = 10**digits // fixed
    target = suffix // fixed
    units = [
        value
        for value in range(1, decimal_modulus)
        if gcd(value, decimal_modulus) == 1
    ]
    index = [-1] * decimal_modulus
    for position, value in enumerate(units):
        index[value] = position
    dp = [0] * len(units)
    dp[index[1]] = 1
    cycle_cache = {}
    for prime in primes_up_to(number):
        if prime not in (2, 5):
            multiplier = prime % decimal_modulus
            if multiplier not in cycle_cache:
                cycle_cache[multiplier] = multiplier_cycles(
                    units, index, multiplier, decimal_modulus
                )
            dp = apply_multiplier(
                dp,
                cycle_cache[multiplier],
                factorial_exponent(number, prime) + 1,
            )
    return dp[index[target]] % MODULUS


if __name__ == "__main__":
    assert divisor_count(12, 12) == 11
    assert divisor_count(50, 123) == 17888
    print(divisor_count(10**6, 65432))
