"""
Project Euler Problem 343: Fractional Sequences
https://projecteuler.net/problem=343

Sum f(k^3) for 1 <= k <= 2,000,000.

Answer: 269533451410884183
"""

from math import isqrt


def primes_through(limit: int) -> list[int]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[:2] = b"\x00\x00"
    for prime in range(2, isqrt(limit) + 1):
        if sieve[prime]:
            start = prime * prime
            sieve[start::prime] = b"\x00" * (
                (limit - start) // prime + 1
            )
    return [
        value for value in range(2, limit + 1)
        if sieve[value]
    ]


def modular_square_root(number: int, prime: int) -> int:
    """Return a square root modulo an odd prime (Tonelli-Shanks)."""
    number %= prime
    if prime % 4 == 3:
        return pow(number, (prime + 1) // 4, prime)

    odd_part = prime - 1
    power_of_two = 0
    while odd_part % 2 == 0:
        odd_part //= 2
        power_of_two += 1

    nonresidue = 2
    while pow(nonresidue, (prime - 1) // 2, prime) != prime - 1:
        nonresidue += 1

    coefficient = pow(nonresidue, odd_part, prime)
    residue_power = pow(number, odd_part, prime)
    root = pow(number, (odd_part + 1) // 2, prime)
    exponent = power_of_two
    while residue_power != 1:
        shift = 1
        squared = residue_power * residue_power % prime
        while squared != 1:
            squared = squared * squared % prime
            shift += 1
        adjustment = pow(
            coefficient, 1 << (exponent - shift - 1), prime
        )
        root = root * adjustment % prime
        coefficient = adjustment * adjustment % prime
        residue_power = residue_power * coefficient % prime
        exponent = shift
    return root


def largest_prime_factors(limit: int,
                          primes: list[int]) -> list[int]:
    result = [0] * (limit + 1)
    for prime in primes:
        for multiple in range(prime, limit + 1, prime):
            result[multiple] = prime
    return result


def quadratic_largest_prime_factors(
        limit: int, primes: list[int]) -> list[int]:
    residuals = [
        value * value - value + 1
        for value in range(limit + 1)
    ]
    largest = [1] * (limit + 1)

    def strip_class(prime: int, root: int) -> None:
        start = root or prime
        for value in range(start, limit + 1, prime):
            residual = residuals[value]
            while residual % prime == 0:
                residual //= prime
            residuals[value] = residual
            largest[value] = prime

    for prime in primes:
        if prime == 2:
            continue
        if prime == 3:
            strip_class(3, 2)
            continue
        if prime % 3 != 1:
            continue
        discriminant_root = modular_square_root(
            prime - 3, prime
        )
        inverse_two = (prime + 1) // 2
        first = (1 + discriminant_root) * inverse_two % prime
        second = (1 - discriminant_root) * inverse_two % prime
        strip_class(prime, first)
        if second != first:
            strip_class(prime, second)

    for value in range(1, limit + 1):
        if residuals[value] > 1:
            largest[value] = residuals[value]
    return largest


def fractional_sequence_sum(limit: int) -> int:
    """Use f(k^3)=LPF((k+1)(k^2-k+1))-1."""
    primes = primes_through(limit + 1)
    linear_factors = largest_prime_factors(limit + 1, primes)
    quadratic_factors = quadratic_largest_prime_factors(
        limit, primes
    )
    return sum(
        max(linear_factors[k + 1], quadratic_factors[k]) - 1
        for k in range(1, limit + 1)
    )


if __name__ == "__main__":
    print(fractional_sequence_sum(2_000_000))
