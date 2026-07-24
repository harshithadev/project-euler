"""
Project Euler Problem 492: Exploding Sequence
https://projecteuler.net/problem=492

Find B(10^9,10^7,10^15).

Answer: 242586962923928
"""

from math import isqrt


RESIDUES_13 = {1, 3, 4, 9, 10, 12}


def primes_up_to(limit):
    flags = bytearray(b"\1") * (limit + 1)
    flags[:2] = b"\0\0"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime : limit + 1 : prime] = b"\0" * (
                (limit - prime * prime) // prime + 1
            )
    return [value for value in range(2, limit + 1) if flags[value]]


def interval_primes(start, end):
    flags = bytearray(b"\1") * (end - start + 1)
    for prime in primes_up_to(isqrt(end)):
        first = max(prime * prime, (start + prime - 1) // prime * prime)
        flags[first - start :: prime] = b"\0" * (
            (end - first) // prime + 1
        )
    return (
        start + offset for offset, flag in enumerate(flags) if flag
    )


def lucas_pair(index, modulus):
    first, second = 0, 1
    for bit in bin(index)[2:]:
        lucas = (2 * second - 11 * first) % modulus
        doubled = first * lucas % modulus
        next_doubled = (second * lucas - 1) % modulus
        if bit == "1":
            first, second = (
                next_doubled,
                (11 * next_doubled - doubled) % modulus,
            )
        else:
            first, second = doubled, next_doubled
    return first, second


def sequence_mod(index, prime):
    order = prime - (1 if prime % 13 in RESIDUES_13 else -1)
    lucas_index = pow(2, index - 1, order)
    first, second = lucas_pair(lucas_index, prime)
    transformed = (2 * second - 11 * first) % prime
    return (transformed - 5) * pow(6, -1, prime) % prime


def exploding_sum(start, width, index):
    return sum(
        sequence_mod(index, prime)
        for prime in interval_primes(start, start + width)
    )


if __name__ == "__main__":
    assert sequence_mod(6, 1_000_000_007) == 203064689
    assert sequence_mod(100, 1_000_000_007) == 456482974
    assert exploding_sum(10**9, 10**3, 10**3) == 23674718882
    assert exploding_sum(10**9, 10**3, 10**15) == 20731563854
    print(exploding_sum(10**9, 10**7, 10**15))
