"""
Project Euler Problem 399: Squarefree Fibonacci Numbers
https://projecteuler.net/problem=399

Find the 100,000,000th squarefree Fibonacci number in the requested format.

Answer: 1508395636674243,6.5e27330467
"""

from collections import defaultdict
from math import floor, gcd, log10, sqrt


LAST_DIGITS_MODULUS = 10 ** 16


def fibonacci_mod(index: int, modulus: int) -> int:
    current, following = 0, 1
    for bit in range(index.bit_length() - 1, -1, -1):
        doubled = current * (2 * following - current) % modulus
        odd = (
            current * current + following * following
        ) % modulus
        if index >> bit & 1:
            current, following = odd, (doubled + odd) % modulus
        else:
            current, following = doubled, odd
    return current


def fibonacci(index: int) -> int:
    current, following = 0, 1
    for bit in range(index.bit_length() - 1, -1, -1):
        doubled = current * (2 * following - current)
        odd = current * current + following * following
        if index >> bit & 1:
            current, following = odd, doubled + odd
        else:
            current, following = doubled, odd
    return current


def primes_up_to(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for prime in range(2, int(sqrt(limit)) + 1):
        if flags[prime]:
            flags[prime * prime::prime] = b"\x00" * (
                (limit - prime * prime) // prime + 1
            )
    return [
        number for number in range(2, limit + 1)
        if flags[number]
    ]


def unique_prime_factors(
    number: int, small_primes: list[int]
) -> list[int]:
    result = []
    for prime in small_primes:
        if prime * prime > number:
            break
        if number % prime == 0:
            result.append(prime)
            while number % prime == 0:
                number //= prime
    if number > 1:
        result.append(number)
    return result


def apparition_rank(
    prime: int, small_primes: list[int]
) -> int:
    if prime == 2:
        return 3
    if prime == 5:
        return 5
    legendre = pow(5, (prime - 1) // 2, prime)
    candidate = prime - 1 if legendre == 1 else prime + 1
    rank = candidate
    for factor in unique_prime_factors(
        candidate, small_primes
    ):
        while (
            rank % factor == 0
            and fibonacci_mod(rank // factor, prime) == 0
        ):
            rank //= factor
    return rank


def prime_bound(maximum_index: int) -> int:
    current, following = 0, 1
    result = 0
    for index in range(1, 200):
        current, following = following, current + following
        result = max(
            result, min(current, maximum_index // index)
        )
        if index > 60 and maximum_index // index <= result:
            break
    return result


def forbidden_moduli(maximum_index: int) -> list[int]:
    maximum_prime = prime_bound(maximum_index)
    primes = primes_up_to(maximum_prime)
    small_primes = primes_up_to(int(sqrt(maximum_prime)) + 1)
    moduli = []
    for prime in primes:
        modulus = prime * apparition_rank(prime, small_primes)
        if modulus <= maximum_index:
            moduli.append(modulus)
    moduli.sort()
    filtered = []
    for modulus in moduli:
        if not any(modulus % previous == 0 for previous in filtered):
            filtered.append(modulus)
    return filtered


def lcm_coefficients(
    moduli: list[int], maximum_index: int
) -> tuple[list[int], list[int]]:
    coefficients: dict[int, int] = defaultdict(int)
    coefficients[1] = 1

    def visit(start: int, current_lcm: int, sign: int) -> None:
        for index in range(start, len(moduli)):
            modulus = moduli[index]
            if current_lcm % modulus == 0:
                continue
            next_lcm = (
                current_lcm // gcd(current_lcm, modulus) * modulus
            )
            if next_lcm > maximum_index:
                continue
            coefficients[next_lcm] -= sign
            visit(index + 1, next_lcm, -sign)

    visit(0, 1, 1)
    items = sorted(coefficients.items())
    return (
        [item[0] for item in items],
        [item[1] for item in items],
    )


def squarefree_index_count(
    index: int, lcms: list[int], coefficients: list[int]
) -> int:
    return sum(
        coefficient * (index // lcm)
        for lcm, coefficient in zip(lcms, coefficients)
    )


def nth_squarefree_index(
    target: int,
    maximum_index: int,
    lcms: list[int],
    coefficients: list[int],
) -> int:
    low, high = 1, maximum_index
    assert squarefree_index_count(
        high, lcms, coefficients
    ) >= target
    while low < high:
        middle = (low + high) // 2
        if squarefree_index_count(
            middle, lcms, coefficients
        ) >= target:
            high = middle
        else:
            low = middle + 1
    return low


def format_fibonacci(index: int) -> str:
    last_digits = fibonacci_mod(
        index, LAST_DIGITS_MODULUS
    )
    logarithm = (
        index * log10((1 + sqrt(5)) / 2)
        - log10(5) / 2
    )
    exponent = floor(logarithm)
    mantissa = round(10 ** (logarithm - exponent), 1)
    if mantissa >= 10:
        mantissa = 1.0
        exponent += 1
    return f"{last_digits:016d},{mantissa:.1f}e{exponent}"


def squarefree_fibonacci(target: int) -> str:
    maximum_index = 200_000_000
    moduli = forbidden_moduli(maximum_index)
    lcms, coefficients = lcm_coefficients(
        moduli, maximum_index
    )
    sample_index = nth_squarefree_index(
        200, maximum_index, lcms, coefficients
    )
    assert sample_index == 260
    assert fibonacci(sample_index) == int(
        "971183874599339129547649988289594072811608739584170445"
    )
    assert (
        format_fibonacci(sample_index)
        == "1608739584170445,9.7e53"
    )
    return format_fibonacci(nth_squarefree_index(
        target, maximum_index, lcms, coefficients
    ))


if __name__ == "__main__":
    print(squarefree_fibonacci(100_000_000))
