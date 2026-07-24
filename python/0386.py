"""
Project Euler Problem 386: Maximum Length of an Antichain
https://projecteuler.net/problem=386

Find the sum of N(n) for 1 <= n <= 10^8.

Answer: 528755790
"""

from array import array
from bisect import bisect_left
from functools import lru_cache
from math import isqrt


SIEVE_LIMIT = 1_000_000


def prime_sieve(limit: int) -> tuple[array, array]:
    odd = bytearray(b"\x01") * (limit // 2)
    odd[0] = 0
    for prime in range(3, isqrt(limit) + 1, 2):
        if odd[prime // 2]:
            start = prime * prime
            odd[start // 2::prime] = b"\x00" * (
                (limit - start) // (2 * prime) + 1
            )
    primes = array("I", [2])
    primes.extend(2 * index + 1
                  for index in range(1, len(odd)) if odd[index])
    prime_counts = array("I", [0]) * (limit + 1)
    count = 0
    for number in range(2, limit + 1):
        if number == 2 or number & 1 and odd[number // 2]:
            count += 1
        prime_counts[number] = count
    return primes, prime_counts


PRIMES, PRIME_COUNTS = prime_sieve(SIEVE_LIMIT)


def integer_root(number: int, degree: int) -> int:
    if degree == 1:
        return number
    if degree == 2:
        return isqrt(number)
    root = int(number ** (1 / degree))
    while (root + 1) ** degree <= number:
        root += 1
    while root ** degree > number:
        root -= 1
    return root


PHI_CACHE: dict[tuple[int, int], int] = {}


def phi(number: int, prime_count: int) -> int:
    if prime_count == 0:
        return number
    if prime_count == 1:
        return number - number // 2
    key = (number, prime_count)
    if number < 200_000 and prime_count < 100 and key in PHI_CACHE:
        return PHI_CACHE[key]
    result = (
        phi(number, prime_count - 1)
        - phi(number // PRIMES[prime_count - 1], prime_count - 1)
    )
    if number < 200_000 and prime_count < 100:
        PHI_CACHE[key] = result
    return result


@lru_cache(None)
def prime_count(number: int) -> int:
    if number < 2:
        return 0
    if number <= SIEVE_LIMIT:
        return PRIME_COUNTS[number]
    a = prime_count(integer_root(number, 4))
    b = prime_count(isqrt(number))
    c = prime_count(integer_root(number, 3))
    result = phi(number, a) + (b + a - 2) * (b - a + 1) // 2
    for index in range(a + 1, b + 1):
        quotient = number // PRIMES[index - 1]
        result -= prime_count(quotient)
        if index <= c:
            limit = prime_count(isqrt(quotient))
            for second in range(index, limit + 1):
                result -= (
                    prime_count(quotient // PRIMES[second - 1])
                    - second + 1
                )
    return result


def antichain_width(exponents: tuple[int, ...]) -> int:
    coefficients = [1]
    for exponent in exponents:
        next_coefficients = [0] * (len(coefficients) + exponent)
        window = 0
        for degree in range(len(next_coefficients)):
            if degree < len(coefficients):
                window += coefficients[degree]
            if degree > exponent:
                window -= coefficients[degree - exponent - 1]
            next_coefficients[degree] = window
        coefficients = next_coefficients
    return max(coefficients)


def exponent_patterns(limit: int) -> list[tuple[int, ...]]:
    patterns: set[tuple[int, ...]] = set()

    def visit(index: int, maximum: int, value: int,
              exponents: list[int]) -> None:
        patterns.add(tuple(exponents))
        prime = PRIMES[index]
        power = 1
        for exponent in range(1, maximum + 1):
            power *= prime
            if value * power > limit:
                break
            exponents.append(exponent)
            visit(index + 1, exponent, value * power, exponents)
            exponents.pop()

    visit(0, 60, 1, [])
    patterns.remove(())
    return list(patterns)


def minimum_product(exponents: tuple[int, ...],
                    excluded: set[int]) -> int:
    result = 1
    index = 0
    for exponent in exponents:
        while PRIMES[index] in excluded:
            index += 1
        result *= PRIMES[index] ** exponent
        index += 1
    return result


def pattern_count(pattern: tuple[int, ...], limit: int) -> int:
    exponents = tuple(sorted(pattern, reverse=True))
    if len(exponents) == 1:
        return prime_count(integer_root(limit, exponents[0]))
    used: list[int] = []
    used_set: set[int] = set()

    def count(position: int, remaining: int,
              previous_equal_prime: int) -> int:
        exponent = exponents[position]
        if position == len(exponents) - 1:
            lower = (
                previous_equal_prime
                if position and exponent == exponents[position - 1]
                else 1
            )
            maximum = integer_root(remaining, exponent)
            result = prime_count(maximum) - prime_count(lower)
            return result - sum(lower < prime <= maximum for prime in used)

        equal_count = 1
        while (
            position + equal_count < len(exponents)
            and exponents[position + equal_count] == exponent
        ):
            equal_count += 1
        later = exponents[position + equal_count:]
        minimum_later = minimum_product(later, used_set)
        if minimum_later > remaining:
            return 0
        maximum = integer_root(
            remaining // minimum_later, exponent * equal_count
        )
        lower = (
            previous_equal_prime + 1
            if position and exponent == exponents[position - 1]
            else 2
        )
        total = 0
        start = bisect_left(PRIMES, lower)
        for prime in PRIMES[start:]:
            if prime > maximum:
                break
            if prime in used_set:
                continue
            prime_power = prime ** exponent
            if (
                prime_power
                * minimum_product(
                    exponents[position + 1:], used_set | {prime}
                )
                > remaining
            ):
                continue
            used.append(prime)
            used_set.add(prime)
            next_previous = (
                prime
                if exponents[position + 1] == exponent
                else 0
            )
            total += count(
                position + 1,
                remaining // prime_power,
                next_previous,
            )
            used_set.remove(prime)
            used.pop()
        return total

    return count(0, limit, 0)


def antichain_sum(limit: int) -> int:
    return 1 + sum(
        antichain_width(pattern) * pattern_count(pattern, limit)
        for pattern in exponent_patterns(limit)
    )


if __name__ == "__main__":
    print(antichain_sum(10 ** 8))
