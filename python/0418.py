"""
Project Euler Problem 418: Factorisation Triples
https://projecteuler.net/problem=418

Find f(43!).

Answer: 1177163565297340320
"""

from bisect import bisect_left, bisect_right
from math import exp, factorial, isqrt, log


def primes_up_to(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if flags[prime]:
            flags[prime * prime::prime] = b"\x00" * (
                (limit - prime * prime) // prime + 1
            )
    return [
        number for number in range(2, limit + 1)
        if flags[number]
    ]


def factorial_exponent(number: int, prime: int) -> int:
    result = 0
    while number:
        number //= prime
        result += number
    return result


def divisors(primes: list[int],
             exponents: list[int]) -> list[int]:
    result = [1]
    for prime, exponent in zip(primes, exponents):
        original = result
        result = []
        power = 1
        for _ in range(exponent + 1):
            result.extend(value * power for value in original)
            power *= prime
    return result


def ranged_divisors(
    low: int, high: int,
    first: list[int], second: list[int],
) -> list[int]:
    result = []
    for factor in second:
        start = bisect_left(first, (low + factor - 1) // factor)
        end = bisect_right(first, high // factor)
        result.extend(
            value * factor for value in first[start:end]
        )
    return result


def factorial_triple_sum(index: int) -> int:
    primes = primes_up_to(index)
    exponents = [
        factorial_exponent(index, prime) for prime in primes
    ]
    split = 0
    divisor_count = 1
    for position, exponent in enumerate(exponents):
        if position and divisor_count * (exponent + 1) > 10 ** 6:
            break
        divisor_count *= exponent + 1
        split = position + 1
    first = divisors(primes[:split], exponents[:split])
    first.sort()
    second = divisors(primes[split:], exponents[split:])
    number = factorial(index)
    cube_root = exp(log(number) / 3)
    window = 1e-6
    while window <= 0.05:
        low_values = ranged_divisors(
            max(1, int(cube_root / (1 + window)) - 2),
            int(cube_root) + 2,
            first, second,
        )
        high_values = ranged_divisors(
            max(1, int(cube_root) - 2),
            int(cube_root * (1 + window)) + 2,
            first, second,
        )
        best = None
        for low in low_values:
            for high in high_values:
                product = low * high
                if number % product:
                    continue
                middle = number // product
                if low <= middle <= high and (
                    best is None
                    or high * best[0] < best[2] * low
                ):
                    best = low, middle, high
        if best is not None:
            return sum(best)
        window *= 2
    raise RuntimeError("no factorisation triple found")


def small_triple_sum(number: int) -> int:
    best = None
    for low in range(1, round(number ** (1 / 3)) + 4):
        if number % low:
            continue
        quotient = number // low
        for middle in range(low, isqrt(quotient) + 1):
            if quotient % middle == 0:
                high = quotient // middle
                if (
                    best is None
                    or high * best[0] < best[2] * low
                ):
                    best = low, middle, high
    return sum(best)


if __name__ == "__main__":
    assert small_triple_sum(165) == 19
    assert small_triple_sum(100100) == 142
    assert factorial_triple_sum(20) == 4034872
    print(factorial_triple_sum(43))
