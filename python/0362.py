"""
Project Euler Problem 362: Squarefree Factors
https://projecteuler.net/problem=362

Find S(10,000,000,000).

Answer: 457895958010
"""

from array import array
from functools import lru_cache
from math import isqrt


SIEVE_LIMIT = 5_000_000


def prime_tables(limit: int) -> tuple[list[int], array]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * (
                (limit - start) // prime + 1
            )
    primes = [
        value for value in range(2, limit + 1)
        if sieve[value]
    ]
    counts = array("I", [0]) * (limit + 1)
    running = 0
    for value in range(limit + 1):
        running += sieve[value]
        counts[value] = running
    return primes, counts


PRIMES, SMALL_PRIME_COUNTS = prime_tables(SIEVE_LIMIT)


def integer_root(number: int, degree: int) -> int:
    if degree == 1:
        return number
    root = int(number ** (1.0 / degree))
    while (root + 1) ** degree <= number:
        root += 1
    while root ** degree > number:
        root -= 1
    return root


phi_cache: dict[tuple[int, int], int] = {}
prime_count_cache: dict[int, int] = {}


def rough_count(number: int, prime_count: int) -> int:
    """Count values <=number not divisible by the first prime_count primes."""
    if prime_count == 0:
        return number
    if prime_count == 1:
        return number - number // 2
    if prime_count == 2:
        return (
            number - number // 2 - number // 3 + number // 6
        )
    if number < 10_000:
        key = number, prime_count
        cached = phi_cache.get(key)
        if cached is not None:
            return cached
        result = (
            rough_count(number, prime_count - 1)
            - rough_count(
                number // PRIMES[prime_count - 1],
                prime_count - 1,
            )
        )
        phi_cache[key] = result
        return result
    return (
        rough_count(number, prime_count - 1)
        - rough_count(
            number // PRIMES[prime_count - 1],
            prime_count - 1,
        )
    )


def prime_count(number: int) -> int:
    """Lehmer's prime-counting algorithm."""
    if number < SIEVE_LIMIT:
        return SMALL_PRIME_COUNTS[number]
    cached = prime_count_cache.get(number)
    if cached is not None:
        return cached
    fourth = prime_count(integer_root(number, 4))
    square = prime_count(isqrt(number))
    cube = prime_count(integer_root(number, 3))
    result = (
        rough_count(number, fourth)
        + (square + fourth - 2) * (square - fourth + 1) // 2
    )
    for first_index in range(fourth, square):
        quotient = number // PRIMES[first_index]
        result -= prime_count(quotient)
        if first_index < cube:
            limit = prime_count(isqrt(quotient))
            for second_index in range(first_index, limit):
                result -= (
                    prime_count(
                        quotient // PRIMES[second_index]
                    )
                    - second_index
                )
    prime_count_cache[number] = result
    return result


def bell_numbers(limit: int) -> list[int]:
    stirling = [[0] * (limit + 1) for _ in range(limit + 1)]
    stirling[0][0] = 1
    for n in range(1, limit + 1):
        for k in range(1, n + 1):
            stirling[n][k] = (
                stirling[n - 1][k - 1]
                + k * stirling[n - 1][k]
            )
    return [sum(row) for row in stirling]


BELL = bell_numbers(10)
SUBSETS = {
    size: [
        tuple(
            index for index in range(size)
            if mask & (1 << index)
        )
        for mask in range(1, 1 << size)
    ]
    for size in range(1, 11)
}


@lru_cache(None)
def squarefree_factorizations(
        exponents: tuple[int, ...]) -> int:
    """Extract a multivariate generating-function coefficient."""
    size = len(exponents)
    if size == 1:
        return 1
    if all(exponent == 1 for exponent in exponents):
        return BELL[size]

    bases = [exponent + 1 for exponent in exponents]
    strides = [1] * size
    for index in range(1, size):
        strides[index] = strides[index - 1] * bases[index - 1]
    state_count = strides[-1] * bases[-1]
    digits = [[
        state // strides[index] % bases[index]
        for state in range(state_count)
    ] for index in range(size)]
    ways = [0] * state_count
    ways[0] = 1
    for subset in SUBSETS[size]:
        delta = sum(strides[index] for index in subset)
        for state in range(delta, state_count):
            previous = state - delta
            if all(
                digits[index][previous] < exponents[index]
                for index in subset
            ):
                ways[state] += ways[previous]
    target = sum(
        exponent * strides[index]
        for index, exponent in enumerate(exponents)
    )
    return ways[target]


def minimum_suffix_product(
        exponents: tuple[int, ...],
        prime_index: int) -> int:
    product = 1
    for offset, exponent in enumerate(exponents):
        product *= PRIMES[prime_index + offset] ** exponent
    return product


def count_prime_tuples(exponents: tuple[int, ...],
                       start: int, limit: int) -> int:
    if len(exponents) == 1:
        maximum = integer_root(limit, exponents[0])
        return max(0, prime_count(maximum) - start)
    total = 0
    maximum_index = len(PRIMES) - len(exponents)
    for index in range(start, maximum_index + 1):
        prime_power = PRIMES[index] ** exponents[0]
        if prime_power > limit:
            break
        new_limit = limit // prime_power
        if minimum_suffix_product(
                exponents[1:], index + 1) > new_limit:
            break
        total += count_prime_tuples(
            exponents[1:], index + 1, new_limit
        )
    return total


SMALLEST_PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)


def exponent_sequences(limit: int) -> list[tuple[int, ...]]:
    result = []

    def generate(index: int, product: int,
                 current: list[int]) -> None:
        if current:
            result.append(tuple(current))
        if index == len(SMALLEST_PRIMES):
            return
        prime = SMALLEST_PRIMES[index]
        prime_power = prime
        exponent = 1
        while product * prime_power <= limit:
            current.append(exponent)
            generate(
                index + 1, product * prime_power, current
            )
            current.pop()
            exponent += 1
            prime_power *= prime

    generate(0, 1, [])
    return result


def squarefree_factorization_sum(limit: int) -> int:
    total = 0
    for exponents in exponent_sequences(limit):
        weight = squarefree_factorizations(
            tuple(sorted(exponents, reverse=True))
        )
        total += weight * count_prime_tuples(
            exponents, 0, limit
        )
    return total


if __name__ == "__main__":
    print(squarefree_factorization_sum(10_000_000_000))
