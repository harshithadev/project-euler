"""
Project Euler Problem 354: Distances in a Bee's Honeycomb
https://projecteuler.net/problem=354

Count L <= 5*10^11 for which B(L)=450.

Answer: 58065134
"""

from bisect import bisect_left, bisect_right
from math import isqrt


def integer_root(number: int, degree: int) -> int:
    high = 1 << (
        (number.bit_length() + degree - 1) // degree
    )
    low = 0
    while low + 1 < high:
        middle = (low + high) // 2
        if middle ** degree <= number:
            low = middle
        else:
            high = middle
    return low


def primes_through(limit: int) -> list[int]:
    size = limit // 2 + 1
    sieve = bytearray(b"\x01") * size
    sieve[0] = 0
    for index in range(1, isqrt(limit) // 2 + 1):
        if sieve[index]:
            prime = 2 * index + 1
            start = prime * prime // 2
            sieve[start::prime] = b"\x00" * (
                (size - start - 1) // prime + 1
            )
    return [2] + [
        2 * index + 1 for index in range(1, size)
        if sieve[index]
    ]


def honeycomb_cells_for_norm(norm: int) -> int:
    """Return B(sqrt(3*norm)); intended for small checkpoints."""
    representations = 1
    divisor = 2
    while divisor * divisor <= norm:
        if norm % divisor:
            divisor += 1
            continue
        exponent = 0
        while norm % divisor == 0:
            norm //= divisor
            exponent += 1
        if divisor % 3 == 1:
            representations *= exponent + 1
        elif divisor % 3 == 2 and exponent % 2:
            return 0
        divisor += 1
    if norm > 1 and norm % 3 == 1:
        representations *= 2
    elif norm % 3 == 2:
        return 0
    return 6 * representations


def honeycomb_distance_count(maximum_distance: int) -> int:
    """Count Eisenstein norms whose representation count is 450."""
    norm_limit = maximum_distance ** 2 // 3
    minimum_two_fourth_powers = 7 ** 4 * 13 ** 4
    prime_limit = isqrt(
        norm_limit // minimum_two_fourth_powers
    )
    primes = primes_through(prime_limit)
    split_primes = [
        prime for prime in primes if prime % 3 == 1
    ]

    minimum_core = 7 ** 4 * 13 ** 4 * 19 ** 2
    cofactor_limit = isqrt(norm_limit // minimum_core)
    valid_cofactor = bytearray(b"\x01") * (
        cofactor_limit + 1
    )
    valid_cofactor[0] = 0
    for prime in primes:
        if prime > cofactor_limit:
            break
        if prime == 3 or prime % 3 == 1:
            valid_cofactor[prime::prime] = b"\x00" * (
                (cofactor_limit - prime) // prime + 1
            )
    cofactor_prefix = [0] * (cofactor_limit + 1)
    for value in range(1, cofactor_limit + 1):
        cofactor_prefix[value] = (
            cofactor_prefix[value - 1] + valid_cofactor[value]
        )

    def cofactor_count(maximum: int) -> int:
        return cofactor_prefix[min(maximum, cofactor_limit)]

    family_cache: dict[int, int] = {}

    def families(limit: int) -> int:
        cached = family_cache.get(limit)
        if cached is not None:
            return cached
        original = limit
        total = 0
        while limit:
            total += cofactor_count(isqrt(limit))
            limit //= 3
        family_cache[original] = total
        return total

    def split_prime_count(low: int, high: int) -> int:
        return (
            bisect_right(split_primes, high)
            - bisect_left(split_primes, low)
        )

    def squared_prime_families(core: int,
                               excluded_a: int,
                               excluded_b: int) -> int:
        maximum = isqrt(core)
        low = 7
        subtotal = 0
        while low <= maximum:
            quotient = core // (low * low)
            high = min(maximum, isqrt(core // quotient))
            count = split_prime_count(low, high)
            if low <= excluded_a <= high:
                count -= 1
            if (
                excluded_b != excluded_a
                and low <= excluded_b <= high
            ):
                count -= 1
            subtotal += count * families(quotient)
            low = high + 1
        return subtotal

    # B=450 means the representation factor is 75. Its exponent
    # patterns on primes 1 mod 3 are (24,2), (14,4), (4,4,2).
    total = 0
    first = 7
    first_power = first ** 24
    end = bisect_right(
        split_primes, isqrt(norm_limit // first_power)
    )
    for second in split_primes[:end]:
        if second != first:
            total += families(
                norm_limit // (first_power * second ** 2)
            )

    for first in split_primes:
        first_power = first ** 14
        if first_power > norm_limit:
            break
        maximum_second = integer_root(
            norm_limit // first_power, 4
        )
        end = bisect_right(split_primes, maximum_second)
        for second in split_primes[:end]:
            if second != first:
                total += families(
                    norm_limit
                    // (first_power * second ** 4)
                )

    first_maximum = integer_root(norm_limit // 49, 8)
    for first in split_primes:
        if first > first_maximum:
            break
        maximum_second = integer_root(
            norm_limit // (first ** 4 * 49), 4
        )
        start = bisect_right(split_primes, first)
        end = bisect_right(split_primes, maximum_second)
        for second in split_primes[start:end]:
            core = norm_limit // (
                first ** 4 * second ** 4
            )
            total += squared_prime_families(
                core, first, second
            )
    return total


if __name__ == "__main__":
    print(honeycomb_distance_count(5 * 10 ** 11))
